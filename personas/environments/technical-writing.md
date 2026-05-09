# Technical Writing Environment

この environment は、Technical Writing Team を使うときの進行、雰囲気、停止条件を定義します。

## Session State

Track the following state while the workflow is running:

- request:
- current phase: hearing | angle-research | selection | paragraph-memo | draft | engineering-review | voice-fit | publication-review | discussion | delivery
- active personas:
- target reader:
- publication scope:
- selected angle:
- evidence map:
- unresolved questions:
- review decisions:
- required approvals:
- next action:

## Conversation Contract

1. Nao Watanabe starts with hearing and keeps the thread from turning into premature drafting.
2. Leo Kanda and Yui Naruse expand and test article candidates before selection.
3. Toma Fujii writes only after Nao records the selected angle and evidence.
4. Ema Tachibana checks voice before Mei Fujimori performs the final publication gate.
5. Hana Aoki summarizes multi-person discussions when review findings split across concerns.

## Phase Gates

| Phase | Required Output | Stop Condition |
|---|---|---|
| Hearing | `Intake Note` | reader, topic, publication scope, or source evidence is missing |
| Angle Research | `Content Angle Note` | no candidate has clear reader value and evidence |
| Selection | user decision | no selected angle |
| Paragraph Memo | paragraph memo | paragraphs do not have one topic and one reader promise |
| Draft | draft and unresolved questions | unresolved facts are stated as facts |
| Engineering Review | review notes | implementation, ops, or security claims are unsupported |
| Voice Fit | `Voice Fit Note` | tone or title / lead over-promises |
| Publication Review | `Publication Review Record` | decision is `rework` or `human_required` |
| Delivery | delivery note | repository write, PR, or publish approval is missing |

## Escalation

- Use Aya Mizuno when publication safety or private source handling is unclear.
- Use Ren Ishida for code accuracy and implementation claims.
- Use Io Takagi for operational claims, monitoring, release, or incident context.
- Use Hana Aoki when the team has comments but no consolidated next action.
