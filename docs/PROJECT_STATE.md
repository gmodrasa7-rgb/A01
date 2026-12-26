# A01 Project State and Continuity Checkpoint

Updated: 2026-12-26
Status: BOOTSTRAP / IMPLEMENTATION NOT YET STARTED

## Canonical objective

Build a one-time-connected, local-first Windows AI agent. The user gives natural-language instructions; the agent plans, requests authorization where required, performs bounded PC actions, verifies actual results, and records failures and recovery. Avoid recurring manual command-copy/paste workflows.

## Repository baseline — observed from GitHub

- Repository: https://github.com/gmodrasa7-rgb/A01
- Visibility: public
- Default branch: main
- Initial commit: c4ae5fac9271eff5cc0872add822fc898f19e3a9
- Initial tree: LICENSE only
- Initial commit date: 2026-12-26T03:23:39Z
- Existing LICENSE is GNU General Public License version 2.

## Project boundaries

- A01 owns executable Windows-local agent implementation.
- AGI Alliance documents are a separate research/documentation area, not evidence that the local agent exists or that a charter is adopted.
- AUREN-9 remains the governance, task, evidence, authorization, audit, recovery, and continuity source. Reuse it; do not clone its core systems.
- A01's initial inference provider is the existing local Ollama installation. No paid API is required for the first milestone.

## Known target PC baseline

Previously reported from user diagnostics; re-check read-only before any installation or settings change:
- Windows 11 Enterprise LTSC x64, build 26100
- AMD Ryzen 5 9600X, 6C/12T; 64 GB RAM
- NVIDIA RTX 5070 Ti, 16 GB VRAM
- Ollama 0.40.4; gpt-oss:20b
- Ollama API: 127.0.0.1:11434
- OLLAMA_NO_CLOUD=1 was reported
- Model directory: C:\\IRIS_WORK\\models
- Python: C:\\sd.webui\\system\\python\\python.exe

## Acceptance gates

| Gate | Required evidence | Status |
|---|---|---|
| P0 Repository/threat boundary | Architecture, threat model, dependency/license review, test plan | NOT_RUN |
| P1 Local bridge | Loopback binding, authentication, health, safe stop/restart tests | NOT_RUN |
| P2 Read-only tools | Windows inventory and independent read-back | PARTIAL: helper exists; PC execution not verified |
| P3 Ollama orchestration | Local tool-call -> schema validation -> executor -> result loop | NOT_RUN |
| P4 Controlled writes | Workspace confinement, approval, atomic write, receipt, read-back | NOT_RUN |
| P5 Desktop interaction | UIA action with observable result and screenshot/accessibility verification | NOT_RUN |
| P6 AUREN integration | Existing task/evidence/authorization/audit path reused | NOT_RUN |
| P7 Reliability | Prompt injection, denial, timeout, restart, idempotency, recovery tests | NOT_RUN |

## Known failures and anti-regression rules

- Do not present plans or documentation as a working agent.
- Do not assume Ollama tool_calls execute themselves; the host must validate and dispatch them.
- Do not assume a working directory is a security sandbox or a blocklist a security boundary.
- Do not install or overwrite Python/CUDA/PyTorch/Ollama/ComfyUI/model data without inventory and explicit approval.
- Keep source claims, local observations, tests, and independent verification separate.
- Interpret user edits narrowly: a change to one clause is not evidence that an entire principle or policy changed. For PR #4, the evidence is limited to the specific clause removal requested by the user. Do not infer the broader rationale or restore it without a new explicit instruction.
- Preserve DRAFT, PROPOSED, NOT_RUN, failures, and unresolved contradictions as such.

## AI handoff and source precedence

Every incoming AI must read README.md and AGENTS.md before acting, then inspect the exact current files, PR diffs, Issues, and recent commits. Distinguish user instructions from AI-generated interpretations. If a normative edit is ambiguous, perform non-destructive source comparison and request clarification before changing its meaning.

## Immediate next work

1. Read AUREN-9 AGENTS.md, Issue #149, current main, open PRs, schema, task lifecycle, and relevant workflows.
2. Complete A01 Issue #2 with a tested read-only PR change-record checker.
3. Continue A01 Issue #1 P0 review and implement the smallest runnable local bridge with health/status and read-only capability.
4. Add reproducible tests and report exact commands, environment, outcomes, read-back evidence, failures, and next action.

## Session rule

Resume from the latest commit and this checkpoint. Update this file after each material milestone with commit SHA, changed files, test results, read-back evidence, failed tests, and next action. Do not ask the user to repeat facts already recorded here.
