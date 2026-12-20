# On-Demand 3D Enclosure Modeling (`wrong-nebula/sculta`)

> 为嵌入式硬件补齐轻量无头 3D 外壳/结构件建模能力（~0.8 MB WASM，免装 Rust/Blender），默认 **关闭全局常驻 MCP** 以保护前缀缓存。

## 1. 工程工具入口

- **工作区路径**：`01_Embedded_Hardware/Tools_Sculta_3D/`
  - `sample_enclosure.sculta`：参数化 PCB 外壳样例（圆角壳体、四角安装柱、USB-C 开孔）
  - `run_sculta_mcp.py`：跨平台封装（Windows 自动选 `npx.cmd` 绕开 PowerShell `.ps1` 策略限制）
  - `mcp_snippet_ondemand.json`：按需合入 `~/.gemini/config/mcp_config.json` 的 MCP 片段（受 `SCULTA_MCP_ROOT` 目录沙箱约束）

## 2. 推荐用法

```bash
# CLI 严格流形导出（零常驻，推荐优先）
python -B 01_Embedded_Hardware/Tools_Sculta_3D/run_sculta_mcp.py \
  --eval 01_Embedded_Hardware/Tools_Sculta_3D/sample_enclosure.sculta \
  --out enclosure.stl --render preview.png --critique

# 查看最新 Sculta-Pipe 语法
npx.cmd -y sculta-3d spec   # Linux 用 npx
```

## 3. 交付前目视门禁

1. 必须开启默认 `--strict` 流形/水密检查，退出码须为 `0`（退出码 `3` 代表流形或布尔失败）；
2. 若需交付 3D 打印或结构评审，加 `--render preview.png` 并目视核验开孔、螺柱位置与壁厚；
3. 会话结束移除 `mcp_config.json` 中的临时 `sculta` 配置，清理临时导出件。
