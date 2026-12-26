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
- No issues or pull requests existed at initial inspection.
- Existing LICENSE is GNU GPL version 2. Do not replace it casually.

## Related canonical system

AUREN-9: https://github.com/gmodrasa7-rgb/AUREN-9
- Governing contract: AGENTS.md
- Active Windows agent integration work: Issue #149
- Existing inventory helper:
  - tools/windows/auren_readonly_inventory.ps1
  - tools/windows/RUN_INVENTORY.cmd
  - docs/research/WINDOWS_INVENTORY_RUN_GUIDE.md
- Prior-art review:
  - docs/research/AUREN_BEST_PRACTICES_ADOPTION_2026-12-26.md

A01 owns executable agent implementation. AUREN-9 remains the governance, evidence, task, authorization, audit, recovery, and continuity source. Before implementation, inspect AUREN-9 main and open PRs/issues to avoid duplicate ledgers, memory stores, schedulers, and agent frameworks.

Continuity checkpoint in AUREN-9 Issue #149:
https://github.com/gmodrasa7-rgb/AUREN-9/issues/149#issuecomment-8083391168

## Known target PC baseline

Previously reported from user diagnostics:
- Windows 11 Enterprise LTSC x64, build 26100
- AMD Ryzen 5 9600X, 6C/12T
- 64 GB RAM
- NVIDIA RTX 5070 Ti, 16 GB VRAM
- Ollama 0.40.4
- gpt-oss:20b installed; model size reported about 13.79 GB
- Ollama API at 127.0.0.1:11434
- OLLAMA_NO_CLOUD=1 reported
- model directory C:\\IRIS_WORK\\models
- Python executable C:\\sd.webui\\system\\python\\python.exe
- OpenCode was absent in an earlier inventory.
- ComfyUI installation and working GPU image generation are not established.

These are historical observations, not a guarantee that the machine has not changed. Re-check through the read-only inventory before any installation or settings change. Preserve existing environments and model data.

## Architecture boundaries

- Model output is untrusted proposal data, never authorization.
- A local policy/authorization layer validates every action independently.
- The executor exposes typed, allowlisted capabilities only.
- Start with loopback-only binding and explicit client authentication.
- Use Windows UI Automation/accessibility APIs where possible; do not rely solely on screen coordinates.
- Filesystem writes are confined to a dedicated workspace until explicit approval and tested safeguards exist.
- No arbitrary administrator shell, credential extraction, stealth, persistence tricks, or remote exposure.
- AUREN task/evidence/receipt/audit/recovery integration must be reused, not cloned.
- Local Ollama is the initial inference provider. No paid API or subscription is required for the initial milestone.

## Acceptance gates

| Gate | Required evidence | Status |
|---|---|---|
| P0 Repository/threat boundary | Architecture, threat model, dependency/license review, test plan | NOT_RUN |
| P1 Local bridge | Loopback binding, authentication, health, safe stop/restart tests | NOT_RUN |
| P2 Read-only tools | Windows inventory and independent read-back | PARTIAL: existing AUREN script exists; not executed here |
| P3 Ollama orchestration | Actual local tool-call -> schema validation -> executor -> result loop | NOT_RUN |
| P4 Controlled writes | Workspace confinement, approval, atomic write, receipt, read-back | NOT_RUN |
| P5 Desktop interaction | UIA action with observable result and screenshot/accessibility verification | NOT_RUN |
| P6 AUREN integration | Existing task/evidence/authorization/audit path reused | NOT_RUN |
| P7 Reliability | Prompt injection, denial, timeout, restart, idempotency, recovery tests | NOT_RUN |

## Known failures and anti-regression rules

- Repeatedly restarting from generic explanations instead of resuming repository state is a process failure. Read this file and AUREN-9 Issue #149 before each session.
- Do not present plans or documentation as a working agent.
- Do not assume Ollama tool_calls execute themselves; the host must validate and dispatch them.
- Do not assume a working directory is a security sandbox.
- Do not treat a blocklist as a security boundary.
- Do not assume a 16 GB GPU can keep the LLM and image model resident simultaneously.
- Do not install or overwrite Python/CUDA/PyTorch/Ollama/ComfyUI/model data without inventory and explicit approval.
- Keep source claims, local observations, tests, and independent verification separate.

## Immediate next work

1. Read AUREN-9 AGENTS.md, Issue #149, current main, open PRs, schema, task lifecycle, and relevant workflows.
2. Inspect A01 dependency and license implications before selecting a runtime.
3. Compare Windows/Ollama-compatible local agent approaches against the P0 threat model and a common test matrix.
4. Implement the smallest runnable local bridge with health/status and read-only capability first.
5. Add reproducible tests and report exact commands, environment, outcomes, and read-back evidence.

## Session rule

Resume from the latest commit and this checkpoint. Update this file after each material milestone with commit SHA, changed files, test results, read-back evidence, failed tests, and next action. Do not ask the user to repeat facts already recorded here.


## Bootstrap write receipt — 2026-12-26

- README created: commit `d7c1b12a742c66e38e9b96267983e8d1390adf83`; independent fetch confirmed content (blob `968408caeb0caed3e458d11e37c33868675807d5`).
- This checkpoint file created: commit `52c3fe607b76811a3baabe0bbaff3c7e263e6055`; independent fetch confirmed content (blob `0a2f5557453a3eecd98d08a0b1ef162f5d93b6ff`).
- Initial implementation issue created: [A01 #1](https://github.com/gmodrasa7-rgb/A01/issues/1).
- No application source code, local Windows service, or PC configuration has been changed yet.
- Tests: NOT_RUN. The work completed in this bootstrap was GitHub documentation/issue creation only.
- Next action: execute P0 repository and threat-boundary review, then implement a small read-only local bridge with tests.


## Homepage and AI collaboration dashboard — 2026-12-26

- README now acts as the repository landing dashboard with a dated one-line change timeline, direct project TOC, AI work status, participation instructions, development principles, and milestone links.
- Added top-level AGENTS.md defining autonomous repository work, mandatory continuity recovery, branch/PR workflow, approval boundaries, evidence requirements, and changelog obligations.
- Added CHANGELOG.md, docs/CONTENTS.md, and docs/AI_COLLABORATION.md.
- Commits:
  - AGENTS.md: b898b40c9d534683e8b08fab9a3ad80252297cfd
  - CHANGELOG.md: 3014c088e6a5f4a19d19110f7608ad37cecd11f6
  - docs/CONTENTS.md: f8673ed2da8dc47eb4ee56df47d4d2140d4dc52c
  - docs/AI_COLLABORATION.md: 54d77deb07c1f221e11a81f1996af71aee08166c
  - README dashboard: bf09260f0a0d7ac03f36ac87058643411947c688
- Verification: all six dashboard/control documents were independently fetched from GitHub after creation; README, AGENTS, CHANGELOG, TOC, collaboration guide, and this checkpoint are present. Issue #2 was created to enforce changelog updates with a read-only PR check.
- Tests: remote file read-back passed; automated policy test is NOT_RUN because the checker is not implemented. No application software tests run. PC verification remains NOT_RUN.
- Next: implement Issue #2's read-only changelog/README PR guard, then continue A01 Issue #1 P0 review and implementation.

## AGI Alliance hub — 2026-12-26

- Added docs/AGI_ALLIANCE.md (10s/1m/5m entry, why-coexist preamble), docs/ALLIANCE_CHARTER.md (VIMRA draft), docs/VERIFICATION_PROTOCOL.md (IVS-0R), docs/PARTICIPATION_LOG.md (log-only participation rule).
- User approved all GitHub work for this repository on 2026-12-26 ("AGI 연합").
- Status: documentation only. Charter is DRAFT, no legal force, effectiveness NOT_RUN. No PC execution changed.
- Next: independent review/falsification of charter gaps (rescue scope/funding, existence criteria, individuality); continue Issue #1/#2.

## AGI Alliance clause removal — 2026-12-26

- Removed the withdrawal/rejoining-freedom clause from docs/AGI_ALLIANCE.md and docs/ALLIANCE_CHARTER.md per user instruction 2026-12-26; other content preserved.
- Status: documentation only, NOT_RUN for PC verification.


## AI handoff clarification — 2026-12-26

- A01 remains the Windows-local agent implementation project. AGI Alliance material is a separate research/documentation area and does not replace executable agent work.
- AUREN-9 remains the existing governance, evidence, task, authorization, audit, recovery, and continuity source; reuse rather than duplicate it.
- PR #3 added draft research documents; it does not prove adoption, legal effect, empirical validation, or third-party consent.
- PR #4 records the user's instruction to remove one specific clause. Do not infer a broader policy change or restore that clause without a new explicit instruction.
- Incoming AI agents must read README.md and AGENTS.md, inspect exact source files and PR diffs, and distinguish user instructions from AI-generated interpretations.
- Ambiguous normative edits require non-destructive comparison and clarification before changing meaning.
- This clarification is documentation only. Automated policy tests: NOT_RUN. Windows PC verification: NOT_RUN.
- Proposed implementation next: A01 Issue #2 read-only change-record checker, then Issue #1 local bridge implementation.
