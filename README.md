# A01 — Local PC Agent

A01 is the implementation project for a persistent, locally operated AI agent that can carry out bounded Windows tasks from natural-language instructions, verify outcomes, and recover from failures.

The target experience is one-time local setup followed by ordinary-language tasking. The user should not have to repeatedly copy commands, run scripts, and relay terminal output.

## Project relationship

- **A01:** executable Windows-local agent, user interface, model/provider adapters, typed tools, and integration tests.
- **AUREN-9:** governing research, task/evidence records, authorization policy, audit, recovery, and continuity. A01 must integrate with existing AUREN capabilities instead of duplicating its task ledger, memory database, scheduler, or generic agent framework.
- **Ollama:** initial local model runtime. The first target is the already installed `gpt-oss:20b` through the local API.
- **IVS-0R:** independent verification discipline. A proposed action is not an executed action; a successful tool response is not independent proof of the resulting state.

See [PROJECT_STATE.md](docs/PROJECT_STATE.md) for the current checkpoint and acceptance gates.

## Target environment

Known user machine baseline (reported/observed in prior diagnostics; re-check before any installation or configuration change):

- Windows 11 Enterprise LTSC x64, build 26100
- AMD Ryzen 5 9600X, 6 cores / 12 threads
- 64 GB RAM
- NVIDIA RTX 5070 Ti, 16 GB VRAM
- Ollama 0.40.4 with `gpt-oss:20b`
- Ollama API: `http://127.0.0.1:11434`
- Existing model directory: `C:\\IRIS_WORK\\models`
- Existing Python environment: `C:\\sd.webui\\system\\python\\python.exe`

Preserve existing Python, CUDA, PyTorch, Ollama, model files, and user data. Do not assume ComfyUI is installed or working until verified.

## Non-negotiable engineering constraints

1. Local-first and no paid API requirement for the initial working system.
2. No unrestricted model-controlled shell, administrator execution, or arbitrary filesystem access.
3. Bind the local control endpoint to loopback; authenticate local clients; reject remote network access by default.
4. Expose narrow, typed, allowlisted tools with explicit schemas and bounded arguments.
5. Separate model proposals from authorization and execution.
6. Require approval for destructive, irreversible, external-publication, credential, financial, or system-wide changes.
7. Record each task, tool call, approval, result, receipt, and recovery event in the AUREN-compatible evidence path.
8. Verify outcomes by reading the affected state back independently.
9. Keep failed attempts, denials, timeouts, and unrun tests visible. Never convert NOT_RUN or INDETERMINATE into PASS.
10. Prefer the smallest tested vertical slice over architecture-only documents.

## Initial delivery sequence

- **P0 — Repository and threat boundary:** define interfaces, trust boundaries, threat model, and acceptance tests.
- **P1 — Local bridge:** start/stop lifecycle, loopback-only API, authentication, health/status, and safe shutdown.
- **P2 — Read-only tools:** Windows inventory, process/application discovery, filesystem metadata, and browser/UI accessibility inspection.
- **P3 — Ollama orchestration:** structured tool-call parsing, schema validation, tool dispatch, result feedback, timeout and retry controls.
- **P4 — Controlled writes:** dedicated workspace only, approval gates, atomic writes, receipts, rollback, and read-back verification.
- **P5 — Desktop interaction:** UI Automation first; coordinate-based input only as a verified fallback with screenshots and checkpoints.
- **P6 — AUREN integration:** reuse the existing task/evidence/authorization/audit/recovery contract; no parallel task or memory store.
- **P7 — Reliability:** adversarial tests, prompt-injection tests, restart/recovery, idempotency, resource limits, and end-to-end Windows validation.

## Completion standard

A milestone is complete only when its code exists, focused and regression tests pass in the stated environment, and the resulting state has been independently read back. A GitHub commit or passing mock test alone does not prove the local Windows agent works.

## License

This repository currently contains the GNU General Public License, version 2. Preserve the existing license and ensure new dependencies and copied code are license-compatible. Do not copy third-party implementation code without checking its exact license and provenance.
