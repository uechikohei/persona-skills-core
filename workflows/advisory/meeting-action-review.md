# Meeting Action Review Workflow

## Purpose

meeting note、review thread、handoff から、決定事項、未決事項、TODO、確認先を整理する。

## Inputs

- meeting note、review thread、handoff、persona comments
- user decision、open questions、constraints
- 期限、owner、approval gate

## Preconditions

何を整理したいか不明な場合は開始しない。状況整理から必要な場合は [project-advisory](project-advisory.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Scope | [Intake PM](../../personas/intake-pm.md) | request, note | review scope | 対象 meeting / thread が不明なら確認する |
| Source Handling | [Evidence Organizer](../../personas/evidence-organizer.md) | note, transcript, thread | sanitized source map | raw log は source policy に従う |
| Decision Summary | [Discussion Facilitator](../../personas/discussion-facilitator.md) | sanitized source | `Decision Summary` | 決定と未決を混ぜない |
| Open Questions | [Discussion Facilitator](../../personas/discussion-facilitator.md) | decisions, unresolved items | `Open Questions` | 判断者が必要なら stakeholder へ渡す |
| Confirmation Path | [Stakeholder Mapper](../../personas/stakeholder-mapper.md) | open questions, owners | `Confirmation Path` | 確認先が不明なら候補を出して止める |
| Handoff | [Delivery Lead](../../personas/delivery-lead.md) | all notes | TODO, owner, due date, next session note | owner / due date が不明なら未確定として残す |

## Output Contract

- 決定事項、未決事項、TODO、確認先、次回開始点を分ける
- raw transcript や private URL を転載しない
- TODO には owner、期限、依存関係を可能な範囲で付ける
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- 外部送信、Slack / Backlog / email 投稿
- raw transcript、company name、person name、private URL を含む転記
- 決定事項として対外表明する内容

## References

- Parent workflow: [project-advisory.md](project-advisory.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
