---
name: company-workflow-specification
description: Convert an approved Company World slice, architecture decision, and Decision Point Registry into implementation-ready Company workflow, Agent, context-memory, A2A, permission, loop-safety, evidence, and acceptance Specifications. Use before Company Project implementation or when implementation is inventing unresolved architecture.
---

# Company Workflow Specification

## Required Context

Load approved Company World artifacts, applicable ADRs, Decision Point Registry, Project Context, active task, and all relevant Specification contracts.

## Workflow

1. Define trigger, inputs, outputs, owner, states, and transitions.
2. Define deterministic steps separately from Decision Points.
3. Reference Human Authority decisions and escalation paths.
4. Specify each justified Company Agent: responsibility, non-goals, Skills, inputs, structured outputs, context, proposals, actions, completion, stop, limits, evidence, and escalation.
5. Specify Context and Memory Contracts; keep Runtime state outside conversation memory.
6. Specify A2A only for approved `CROSS_DOMAIN` Decision Points.
7. Define code ownership as Factory Internal, Deliverable Runtime Capability, or Company-Specific.
8. Define adapters, permissions, loop guards, retry, budget, duplicate, recovery, idempotency, audit, and Factory Detachment requirements.
9. Define acceptance criteria and required validation evidence.
10. Validate schemas and submit the package for independent review and required approval.

## Rules

- Do not hide architecture in prompts or code-generation instructions.
- Do not place company business meaning in reusable SDK capability definitions.
- Do not require live Factory authority or credentials in Company Runtime.
- Produce the smallest sufficient Specification for the approved loop.

## Completion

Complete when Developer Agent can implement without inventing business truth, architecture, permissions, memory behavior, or safety boundaries.
