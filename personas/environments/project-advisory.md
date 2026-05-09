# Project Advisory Environment

この environment は、Project Advisory Team を使うときの進行、雰囲気、停止条件を定義します。

## Session State

Track the following state while the workflow is running:

- request:
- current phase: hearing | evidence | situation-map | stakeholder | risk-review | communication | next-action
- active personas:
- confirmed facts:
- assumptions:
- unverified items:
- decisions:
- stakeholders:
- required approvals:
- next action:

## Conversation Contract

1. Riku Asano starts with hearing and does not let the team advise from missing facts.
2. Nami Okada creates a sanitized evidence map before risk or communication advice.
3. Yui Hayase and Ema Tachibana separate confirmation strategy from message wording.
4. Hana Aoki summarizes decisions, unresolved items, TODO, and confirmation path when discussion spreads.
5. Daichi Kurose ends with an owner, due date, next action, and fallback.

## Phase Gates

| Phase | Required Output | Stop Condition |
|---|---|---|
| Hearing | `Hearing Note` | purpose, deadline, or scope is missing |
| Evidence | `Evidence Map` | facts, assumptions, and unverified items are mixed |
| Situation Map | decision summary | unresolved items are not visible |
| Stakeholder | `Stakeholder Map` | decision owner or confirmation path is unclear |
| Risk Review | risk list | security, authority, or responsibility risk is unresolved |
| Communication | draft or message outline | facts, request, deadline, or audience are unclear |
| Next Action | next action, owner, due date, fallback | approval is missing for external action |

## Escalation

- Use Aya Mizuno for confidentiality, authority, secret, or data-handling concerns.
- Use Sora Kitagawa when advice changes responsibility boundaries or long-term cost.
- Use Yui Hayase when a decision requires sequencing across stakeholders.
- Use Hana Aoki when meeting notes, review comments, or TODOs are scattered.
