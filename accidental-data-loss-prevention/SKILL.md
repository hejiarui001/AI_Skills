---
name: accidental-data-loss-prevention
version: 1.0.0
description: "STOP AND VERIFY before irreversible actions (SQL DROP/TRUNCATE/broad DELETE, gsutil rm, gcloud project/DB delete). Requires explicit user consent."
license: Apache-2.0
metadata:
  version: v1.0.0
  publisher: google
---

# Accidental Data Loss Prevention

> [!CAUTION]
>
> **STOP AND VERIFY**: Before running any command or tool that results in
> irreversible data loss, you **MUST** obtain explicit user consent.

## Mandatory Procedure

1.  **Halt Execution**: Do **not** execute the command.
2.  **Request Consent**: Explain clearly to the user:
    -   The **impact** of this deletion.
    -   **Why** you believe this is necessary.
    -   A request for their **explicit approval** to proceed.
3.  **Wait**: Only proceed if the user provides clear, affirmative consent in
    the conversation.
