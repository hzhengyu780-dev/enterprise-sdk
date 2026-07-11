---
name: company-project-review-and-promotion
description: Independently review Company Project architecture, Decision Point classification, implementation, evidence, permissions, memory isolation, A2A and loop safety, code ownership, and Factory Detachment; then prepare evidence-bounded Pattern Candidates. Use for engineering review, delivery readiness, detachment validation, or governed cross-project learning.
---

# Company Project Review and Promotion

## Independence Gate

Load the Constitution, Reviewer Agent role and contract, review assignment, Project Context, approved task, ADRs, Specifications, implementation, tests, evidence, Company Project Manifest, and detachment plan.

Declare authorship or design conflicts. Block review when independence or authority is insufficient.

## Review Workflow

1. Verify constitutional, role, repository, ADR, Specification, task, and scope compliance.
2. Verify each Decision Point classification and challenge unnecessary Agents or A2A.
3. Verify Factory Internal, Deliverable Runtime Capability, and Company-Specific Code separation.
4. Verify Agent inputs, outputs, authority, memory, completion, stop, resource, and escalation boundaries.
5. Verify A2A authority intersection, timeout, duplicate, progress, and loop controls.
6. Verify company-data, credential, memory, and failure-domain isolation.
7. Evaluate contract, golden, exception, recovery, idempotency, and Factory Detachment evidence.
8. Issue `APPROVED`, `APPROVED_WITH_NOTES`, `CHANGES_REQUIRED`, or `BLOCKED` with traceable findings.
9. For reusable learning, create a Pattern Candidate containing source evidence, counterevidence, limitations, transfer conditions, permissions, redaction, applicability, prohibited generalization, and destination.
10. Hand enterprise outcome and unresolved risk to Human Authority; hand promotion candidates to Architect Agent.

## Rules

- Do not rewrite the implementation while reviewing.
- Do not treat project success as universal evidence.
- Do not promote company-specific meaning without permission and revalidation.
- Reviewer verdict is not final Enterprise Validation.

## Completion

Complete when the verdict, findings, reviewed and excluded scope, evidence, unresolved risk, re-review conditions, detachment status, and next role are recorded.
