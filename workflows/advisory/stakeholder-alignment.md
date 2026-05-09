# Stakeholder Alignment Workflow

## Purpose

確認先、確認順、合意形成、期待値調整、説明方針を focused advisory として整理する。

## Inputs

- decision memo、risk note、ticket、meeting note、相談内容
- 関係者、owner、reviewer、承認者、期限
- 変更内容、影響範囲、未決事項

## Preconditions

目的、期限、影響範囲が分からない場合は開始しない。状況整理から必要な場合は [project-advisory](project-advisory.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Situation | [Discussion Facilitator](../../personas/discussion-facilitator.md) | request, notes | decision summary, unresolved items | 論点が多い場合は一度整理する |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | ticket, meeting note, repo | `Evidence Map` | private source は source policy に従う |
| Stakeholder Map | [Stakeholder Mapper](../../personas/stakeholder-mapper.md) | situation, owners, impact | `Stakeholder Map` | 誰が判断者か不明なら候補を出して止める |
| Confirmation Path | [Stakeholder Mapper](../../personas/stakeholder-mapper.md) | map, risks, deadline | `Confirmation Path` | 先に合意すべき前提を明示する |
| Message Draft | [Brand Voice Reviewer](../../personas/brand-voice-reviewer.md) | audience, facts, request | message outline or draft | 外部送信は human approval |
| Next Action | [Delivery Lead](../../personas/delivery-lead.md) | all notes | owner, due date, fallback | 判断できない場合は追加証跡を明記する |

## Output Contract

- 判断者、相談相手、共有だけでよい相手を分ける
- 確認順、添付すべき根拠、依頼文面の骨子を出す
- 合意済み、未合意、未確認を混ぜない
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- 外部送信、Slack / Backlog / email 投稿
- company name、person name、private URL を含む転記
- customer-facing system や責任分界に関わる判断

## References

- Parent workflow: [project-advisory.md](project-advisory.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
