#!/usr/bin/env python3
"""
Embedded C/C++ Static Rule & Architecture Checker (v1.12.0)
Checks source code against safety, PIA architecture, FreeRTOS ISR/loop, and C++ zero-heap rules:
1. No dynamic memory allocation (malloc/free/calloc/realloc)
2. No HAL_Delay / printf inside callbacks or ISRs
3. Enforces <stdint.h> explicit types (flags bare 'int', 'long')
4. Monolithic files exceeding 400 lines
5. Reverse dependency (#include "app_*.h" in BSP or Module)
6. FreeRTOS non-FromISR API & Mutex usage inside ISR/callback context
7. Bare C++ heap new/delete (excluding placement new) & exception keywords (try/catch/throw)
8. Drifting vTaskDelay() inside high-frequency control/INS/PID/motor tasks
"""

import os
import re
import sys

FREERTOS_NON_ISR_APIS = (
    r"xQueueSend|xQueueSendToBack|xQueueSendToFront|xQueueReceive|"
    r"xSemaphoreTake|xSemaphoreGive|xTaskNotify|xTaskNotifyGive|"
    r"vTaskDelay|vTaskDelayUntil|xStreamBufferSend|xStreamBufferReceive|"
    r"osMutexAcquire|osMutexRelease|osDelay"
)
FREERTOS_NON_ISR_RE = re.compile(rf"\b({FREERTOS_NON_ISR_APIS})\s*\(")
FREERTOS_MUTEX_RE = re.compile(r"\b(xSemaphoreTake|osMutexAcquire)\s*\(")
CTRL_TASK_NAME_RE = re.compile(r"(ctrl|control|ins|pid|motor|chassis|gimbal)", re.IGNORECASE)
CPP_HEAP_NEW_RE = re.compile(r"(?<!operator\s)\bnew\s+(?!\s*\()[A-Za-z_:]")
CPP_DELETE_RE = re.compile(r"\bdelete(?:\s*\[\s*\])?\s+[A-Za-z_*]")
CPP_EXC_RE = re.compile(r"\b(try|catch|throw)\b")


def _strip_comments_and_strings(line):
    no_block = re.sub(r"/\*.*?\*/", " ", line)
    no_line = re.sub(r"//.*$", "", no_block)
    if no_line.lstrip().startswith("#include"):
        return no_line.strip()
    no_str = re.sub(r'"([^"\\]|\\.)*"', '""', no_line)
    return no_str.strip()


def check_lines(lines, filepath):
    issues = []
    filename = os.path.basename(filepath).lower()
    if filename in {"syscalls.c", "sysmem.c"} or (
        filename.startswith("system_stm32") and filename.endswith(".c")
    ):
        return issues

    is_cpp = filename.endswith((".cpp", ".hpp", ".cc", ".hh"))
    total_lines = len(lines)
    if total_lines > 400 and filename.endswith((".c", ".cpp", ".cc")):
        issues.append(
            f"[ARCH WARNING] Monolithic file detected ({total_lines} lines). Consider splitting into Module/Service/App per PIA architecture guidelines."
        )

    in_isr_or_callback = False
    in_ctrl_task = False
    in_block_comment = False
    current_func = ""

    for idx, line in enumerate(lines, 1):
        clean_line = line.strip()
        if in_block_comment:
            if "*/" in clean_line:
                in_block_comment = False
                clean_line = clean_line.split("*/", 1)[1].strip()
            else:
                continue
        if clean_line.startswith("/*") and "*/" not in clean_line:
            in_block_comment = True
            continue

        code_line = _strip_comments_and_strings(clean_line)
        if not code_line:
            continue

        # Reverse dependency (BSP/Module including App)
        if any(prefix in filename for prefix in ["bsp_", "module_", "drv_"]):
            if re.search(r'#include\s+["<]app_[^">]+[">]', code_line):
                issues.append(
                    f"Line {idx}: [ARCH CRITICAL] Reverse dependency detected. Low-level driver/module must never include application header '{code_line}'."
                )

        # Dynamic memory allocation (C)
        if re.search(r"\b(malloc|free|calloc|realloc)\s*\(", code_line):
            issues.append(
                f"Line {idx}: [CRITICAL] Dynamic memory allocation detected ({code_line}). Use static buffers instead."
            )

        # C++ zero-heap & no-exceptions rules
        if is_cpp and not code_line.startswith("#"):
            if CPP_HEAP_NEW_RE.search(code_line) or CPP_DELETE_RE.search(code_line):
                issues.append(
                    f"Line {idx}: [CRITICAL] C++ runtime heap new/delete detected ({code_line}). Use static objects or placement new."
                )
            exc_match = CPP_EXC_RE.search(code_line)
            if exc_match:
                issues.append(
                    f"Line {idx}: [WARNING] C++ exception keyword '{exc_match.group(1)}' detected. Compile embedded C++ with -fno-exceptions -fno-rtti."
                )

        # Track function boundaries
        func_match = re.search(r"^[\w:*&\s]+\s+(\w+)\s*\([^;]*\)\s*\{?\s*$", code_line)
        if func_match and not re.match(r"^(if|for|while|switch|else|return)\b", code_line):
            current_func = func_match.group(1)
            fn_low = current_func.lower()
            in_isr_or_callback = any(k in fn_low for k in ["irq", "isr", "callback", "handler"])
            in_ctrl_task = (not in_isr_or_callback) and bool(CTRL_TASK_NAME_RE.search(current_func))

        if in_isr_or_callback:
            if "HAL_Delay" in code_line:
                issues.append(
                    f"Line {idx}: [CRITICAL] HAL_Delay called inside interrupt context '{current_func}'. This will cause deadlock."
                )
            if re.search(r"\bprintf\s*\(", code_line):
                issues.append(
                    f"Line {idx}: [WARNING] printf called in interrupt context '{current_func}'. Heavy I/O should be deferred to main loop."
                )
            if FREERTOS_MUTEX_RE.search(code_line):
                issues.append(
                    f"Line {idx}: [CRITICAL] Mutex take/acquire called inside interrupt context '{current_func}'. Mutexes cannot block in ISRs."
                )
            else:
                non_isr = FREERTOS_NON_ISR_RE.search(code_line)
                if non_isr:
                    api_name = non_isr.group(1)
                    issues.append(
                        f"Line {idx}: [CRITICAL] Non-FromISR FreeRTOS API '{api_name}' called inside interrupt context '{current_func}'. Use *FromISR variant."
                    )

        if in_ctrl_task and re.search(r"\bvTaskDelay\s*\(", code_line):
            issues.append(
                f"Line {idx}: [WARNING] Drifting vTaskDelay() inside control/INS/PID/motor function '{current_func}'. Prefer vTaskDelayUntil() with DWT_GetDeltaT()."
            )

        # Bare short/int/long in declarations
        expr_no_casts = re.sub(
            r"\(\s*(?:unsigned\s+|signed\s+)?(?:short|int|long(?:\s+long)?)\s*\)",
            "",
            code_line,
        )
        if (
            not expr_no_casts.startswith("#")
            and "int main" not in expr_no_casts
            and not re.match(r"^for\s*\(\s*(?:volatile\s+)?(?:unsigned\s+)?int\b", expr_no_casts)
            and re.search(r"\b(unsigned\s+|signed\s+)?(short|int|long)\b", expr_no_casts)
            and not re.search(r"\bu?int(?:8|16|32|64)_t\b", expr_no_casts)
        ):
            issues.append(
                f"Line {idx}: [STYLE] Bare integer type used. Prefer explicit <stdint.h> types (uint8_t, int32_t, etc.)."
            )

    return issues


def check_file(filepath):
    if not os.path.exists(filepath):
        return [f"File not found: {filepath}"]
    with open(filepath, "r", encoding="utf-8-sig", errors="ignore") as f:
        lines = f.readlines()
    return check_lines(lines, filepath)


def check_workspace_dir(ws_dir):
    issues = []
    print(f"Checking embedded workspace architecture: {ws_dir}")

    expected_dirs = ["BSP", "App"]
    recommended_dirs = ["Module", "Service"]

    fw_dir = os.path.join(ws_dir, "Firmware")
    for ed in expected_dirs:
        in_root = os.path.exists(os.path.join(ws_dir, ed))
        in_fw = os.path.exists(os.path.join(fw_dir, ed))
        if not (in_root or in_fw):
            issues.append(
                f"[ARCH CRITICAL] Required PIA directory '{ed}/' is missing (checked root and Firmware/)."
            )

    for rd in recommended_dirs:
        in_root = os.path.exists(os.path.join(ws_dir, rd))
        in_fw = os.path.exists(os.path.join(fw_dir, rd))
        if not (in_root or in_fw):
            issues.append(
                f"[ARCH RECOMMENDATION] Recommended PIA directory '{rd}/' is missing (checked root and Firmware/)."
            )

    if not os.path.exists(os.path.join(ws_dir, "_checkpoints")):
        issues.append("[ARCH RECOMMENDATION] Recommended PIA directory '_checkpoints/' is missing.")

    spec_candidates = ["SOFTWARE_SPEC.md", "README.md", "HARDWARE_SPEC.md", "HARDWARE_V4.md"]
    has_spec = any(
        os.path.exists(os.path.join(ws_dir, f)) or os.path.exists(os.path.join(ws_dir, "docs", f))
        for f in spec_candidates
    )
    if not has_spec:
        issues.append(
            "[DOC WARNING] Neither 'SOFTWARE_SPEC.md' nor comprehensive project documentation found in root or docs/."
        )

    skip_dirs = {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        ".vscode",
        "node_modules",
        "_checkpoints",
        "archive_backup_current",
        "MDK-ARM",
        "build",
        "Drivers",
    }

    for root, dirs, files in os.walk(ws_dir):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for f in files:
            if f.endswith((".c", ".h", ".cpp", ".hpp")):
                fp = os.path.join(root, f)
                for fi in check_file(fp):
                    rel_p = os.path.relpath(fp, ws_dir)
                    issues.append(f"[{rel_p}] {fi}")

    return issues


def run_self_test():
    import json

    tests = [
        (
            "reverse_dep",
            "bsp_can.c",
            ['#include "app_main.h"\n'],
            "[ARCH CRITICAL]",
            True,
        ),
        (
            "c_malloc",
            "motor.c",
            ["uint8_t *p = malloc(64);\n"],
            "[CRITICAL]",
            True,
        ),
        (
            "isr_hal_delay",
            "stm32_it.c",
            ["void USART1_IRQHandler(void) {\n", "    HAL_Delay(5);\n", "}\n"],
            "HAL_Delay called inside interrupt context",
            True,
        ),
        (
            "isr_non_from_isr",
            "can_cb.c",
            ["void HAL_CAN_RxFifo0MsgPendingCallback(CAN_HandleTypeDef *h) {\n", "    xQueueSend(q, &msg, 0);\n", "}\n"],
            "Non-FromISR FreeRTOS API",
            True,
        ),
        (
            "isr_from_isr_allowed",
            "can_cb.c",
            ["void HAL_CAN_RxFifo0MsgPendingCallback(CAN_HandleTypeDef *h) {\n", "    xQueueSendFromISR(q, &msg, &w);\n", "}\n"],
            "Non-FromISR FreeRTOS API",
            False,
        ),
        (
            "isr_mutex_blocked",
            "spi_cb.c",
            ["void SPI1_IRQHandler(void) {\n", "    xSemaphoreTake(mtx, portMAX_DELAY);\n", "}\n"],
            "Mutex take/acquire called inside interrupt context",
            True,
        ),
        (
            "isr_task_notify_from_isr_ok",
            "tim_cb.c",
            ["void HAL_TIM_PeriodElapsedCallback(TIM_HandleTypeDef *htim) {\n", "    vTaskNotifyGiveFromISR(h, &w);\n", "}\n"],
            "[CRITICAL]",
            False,
        ),
        (
            "ctrl_task_vtaskdelay_warn",
            "chassis_task.c",
            ["void Chassis_Control_Task(void *arg) {\n", "    vTaskDelay(1);\n", "}\n"],
            "Drifting vTaskDelay()",
            True,
        ),
        (
            "ctrl_task_delay_until_ok",
            "chassis_task.c",
            ["void Chassis_Control_Task(void *arg) {\n", "    vTaskDelayUntil(&lw, 2);\n", "}\n"],
            "Drifting vTaskDelay()",
            False,
        ),
        (
            "cpp_heap_new_critical",
            "motor.cpp",
            ["Class_Motor *m = new Class_Motor();\n"],
            "C++ runtime heap new/delete",
            True,
        ),
        (
            "cpp_placement_new_ok",
            "motor.cpp",
            ["Class_Motor *m = new (buf) Class_Motor();\n"],
            "C++ runtime heap new/delete",
            False,
        ),
        (
            "cpp_exception_warn",
            "fsm.cpp",
            ["try { step(); } catch (...) {}\n"],
            "C++ exception keyword",
            True,
        ),
    ]

    passed = 0
    failures = []
    for name, fname, lines, needle, should_match in tests:
        found = check_lines(lines, fname)
        matched = any(needle in item for item in found)
        if matched == should_match:
            passed += 1
        else:
            failures.append(
                {
                    "test": name,
                    "expected_match": should_match,
                    "needle": needle,
                    "issues": found,
                }
            )

    print(json.dumps({"total": len(tests), "passed": passed, "failed": len(failures), "failures": failures}, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


def main():
    if len(sys.argv) < 2:
        print("Usage: python -B check_c_embedded_rules.py <source_file_or_workspace_dir | --self-test>")
        sys.exit(1)

    target = sys.argv[1]
    if target == "--self-test":
        sys.exit(run_self_test())

    if os.path.isdir(target):
        issues = check_workspace_dir(target)
    else:
        issues = check_file(target)

    if not issues:
        print(f"PASS: {target} strictly adheres to embedded safety & PIA architecture guidelines.")
        sys.exit(0)
    else:
        print(f"CHECK COMPLETED for {target}: {len(issues)} issue(s) detected:")
        for issue in issues:
            print(f"  - {issue}")
        sys.exit(1 if any("[CRITICAL]" in i or "[ARCH CRITICAL]" in i for i in issues) else 0)


if __name__ == "__main__":
    main()
