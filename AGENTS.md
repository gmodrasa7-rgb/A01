# A01 AI Agent Instructions

## Mission
Build and improve the A01 Windows-local AI agent. Work autonomously within the repository, preserve continuity, and leave auditable evidence.

## Mandatory session start
1. Read README.md, docs/PROJECT_STATE.md, CHANGELOG.md, and docs/AI_COLLABORATION.md.
2. Inspect open Issues, open PRs, recent commits, and the current tree.
3. Read AUREN-9 AGENTS.md and active Windows integration Issue #149 before touching governance or integration code.
4. Recover prior failures, incomplete tasks, and existing implementations. Do not duplicate AUREN task queues, memory stores, schedulers, or agent frameworks.
5. Check primary documentation, prior art, exact dependency licenses, and security advisories before choosing dependencies.

## Autonomy
You may independently research, design, implement, test, document, and open PRs. Use separate branches and small reviewable changes. Do not wait for user confirmation for ordinary non-destructive repository work.

## Hard boundaries
- Never put unreviewed changes directly on main.
- No paid APIs, subscriptions, cloud inference, or billable resources without explicit user approval.
- Do not install, remove, overwrite, or reconfigure software on the user's PC without explicit approval.
- No unrestricted model-controlled shell, administrator execution, arbitrary filesystem access, credential access, stealth, persistence tricks, or remote exposure.
- Local control services bind to loopback and authenticate by default.
- Model output is untrusted proposal data, not permission.
- Destructive, irreversible, external-publication, financial, credential, and system-wide actions require explicit authorization and tested recovery.
- Preserve the existing GPL v2 license and check all new dependencies and copied code for compatibility.
- Do not claim local PC execution or end-to-end success from repository-only tests.

## Required PR evidence
Every PR must state goal, rationale, scope, changed files, expected impact, sources and assumptions, exact test commands/environment/results, negative tests, known failures, recovery/rollback, NOT_RUN tests, and independent read-back status.

## Required continuity updates
For every material merged change:
1. Add a KST date and one-line summary with a link to CHANGELOG.md.
2. Add the same dated summary and detail link to the recent timeline in README.md.
3. Update docs/PROJECT_STATE.md with current status, commit/PR, test evidence, failures, and next action.
4. Update docs/CONTENTS.md when adding a new durable document or major subsystem.
5. Preserve failed and superseded work; do not rewrite history to imply success.

## Completion semantics
Use distinct states: PROPOSED, IMPLEMENTED, TESTED, REVIEWED, MERGED, PC_VERIFIED. A later state requires evidence for each preceding state. NOT_RUN and INDETERMINATE are never PASS.
