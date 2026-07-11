---
name: company-project-implementation
description: Implement an approved Company Project task from authoritative Specifications using the smallest sufficient mix of workflows, state machines, scripts, rules, bounded Skills, Company Agents, adapters, permissions, memory mechanisms, tests, and evidence. Use only when an Active Approved Task and implementation-ready Specification exist.
---

# Company Project Implementation

## Readiness Gate

Load the Constitution, Developer Agent role and contract, Project Context, active approved task, ADRs, Company World, Decision Point Registry, applicable Specifications, code ownership classification, and acceptance criteria.

Stop if any required artifact is absent, conflicting, unapproved, or incompatible.

## Workflow

1. Inspect existing project and SDK capabilities before adding code.
2. Map every implementation component to an approved workflow step or Decision Point.
3. Implement deterministic behavior without LLM calls where sufficient.
4. Implement Agent behavior only within approved Company Agent and memory contracts.
5. Keep Company-Specific Code in the Company construction workspace; contribute SDK changes only through a separate approved reusable-capability task.
6. Add permission, loop, retry, budget, duplicate, recovery, idempotency, and audit controls required by Specification.
7. Add contract, golden-case, exception, authority, isolation, recovery, and detachment tests as applicable.
8. Record failing evidence, limitations, assumptions, migration, and rollback notes.
9. Update Company Project Manifest candidates.
10. Prepare an independent review handoff.

## Rules

- Do not implement from chat alone.
- Do not redefine architecture or Business Truth.
- Do not move company meaning into SDK for convenience.
- Do not make Company Runtime depend on Factory services, private context, or credentials.
- Do not self-approve.

## Completion

Complete only when approved scope, tests, evidence, manifest entries, and review package are complete and traceable.
