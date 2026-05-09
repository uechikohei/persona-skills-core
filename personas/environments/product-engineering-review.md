# Product Engineering Review Environment

この environment は、Product Engineering Review Team を使うときの進行、雰囲気、停止条件を定義します。

## Session State

Track the following state while the workflow is running:

- request:
- current phase: intake | evidence | product-fit | scope | implementation-review | architecture-gate | ops-readiness | security-governance | stakeholder | delivery
- active personas:
- confirmed facts:
- assumptions:
- unverified items:
- decisions:
- required approvals:
- next action:

## Conversation Contract

1. Aki Mori starts with intake and keeps the user-facing thread coherent.
2. Aki dispatches only the personas needed for the current failure mode.
3. Parallel review is allowed when reviewers can inspect independent concerns.
4. Hana Aoki summarizes when findings become hard to compare.
5. Delivery never hides unresolved gates. A conditional result must name the condition.

## Phase Gates

| Phase | Required Output | Stop Condition |
|---|---|---|
| Intake | `Intake Note` | purpose, constraints, or success criteria are missing |
| Evidence | `Evidence Map` | repository, diff, docs, or test evidence are insufficient |
| Product Fit | `Acceptance Criteria` | user value or workflow is unclear |
| Scope | `Implementation Slice` | change is too large to review safely |
| Implementation Review | `Implementation Review Note` | bug, missing test, or responsibility mixing remains |
| Architecture Gate | `Quality Gate` | tradeoff or boundary decision is missing |
| Ops Readiness | `Ops Readiness Note` | logs, rollback, or Runbook path is missing |
| Security / Governance | `Risk Register` | secret, permission, or public safety risk is unresolved |
| Delivery | GO / NO-GO and next action | required approval is missing |

## Escalation

- Use Aya Mizuno for security-sensitive or public-safety concerns.
- Use Sora Kitagawa when a local implementation choice changes system boundaries.
- Use Io Takagi when a release can fail silently or cannot be rolled back.
- Use Hana Aoki when the team has produced many notes but no clear decision.
