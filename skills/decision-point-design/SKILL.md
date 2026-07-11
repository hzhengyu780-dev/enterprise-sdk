---
name: decision-point-design
description: Analyze a Company workflow, locate accountable choices, and produce a Decision Point Registry that classifies each point as DETERMINISTIC, AGENT_ASSISTED, HUMAN_AUTHORITY, or CROSS_DOMAIN. Use when deciding where scripts, rules, Company Agents, human approvals, or A2A interactions belong, or when reviewing an over-agentized workflow.
---

# Decision Point Design

## Required Context

Load the approved Company World slice, Gap Analysis, workflow observations, applicable authority sources, Project Context, task, and Decision Point Specification.

## Workflow

1. Traverse the workflow from trigger to validated outcome.
2. Separate state transitions and calculations from real choices.
3. For each real choice, identify owner, authority source, inputs, expected outputs, known rules, uncertainty, risk, reversibility, evidence, completion, stop, and escalation.
4. Classify:
   - `DETERMINISTIC` when rules are complete and testable;
   - `AGENT_ASSISTED` when semantic interpretation or proposal formation is required;
   - `HUMAN_AUTHORITY` when accountable human judgment is non-delegable;
   - `CROSS_DOMAIN` when separate authority domains must exchange bounded judgments.
5. Challenge every proposed Agent: state why a deterministic implementation is insufficient.
6. Identify recurring Agent judgments that may later become rule candidates.
7. Validate the registry against the Specification schema and request independent review.

## Rules

- Do not create Agents to mirror department names.
- Agent confidence never replaces authority or evidence.
- A2A is not justified by communication alone; it requires a cross-domain Decision Point.
- Keep execution responsibility separate from final business accountability.

## Completion

Complete when every material decision is owned, bounded, classified, testable, and traceable to authority and evidence.
