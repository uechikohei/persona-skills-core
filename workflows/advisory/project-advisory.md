# Project Advisory Workflow

## Purpose

業務プロジェクトや日々の進め方について、事実、証跡、確認先、リスク、次アクションを整理する。

## Inputs

- ユーザー相談、meeting note、ticket、handoff、Slack / Backlog 下書き
- repository、Git diff、CI output、運用証跡
- 期限、関係者、承認条件、公開範囲

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Hearing | [Intake PM](../../personas/intake-pm.md) | user request | fact / inference / unverified split, open questions | 目的、期限、相談範囲が曖昧なら確認で止める |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | tickets, notes, repo, logs | `Evidence Map`, missing evidence | private source をそのまま転載しない |
| Situation Map | [Discussion Facilitator](../../personas/discussion-facilitator.md) | hearing, evidence | decision summary, unresolved items | 論点が多い場合はここで一度圧縮する |
| Stakeholder | [Stakeholder Mapper](../../personas/stakeholder-mapper.md) | situation, owners, impact | `Stakeholder Map`, confirmation path | 誰に確認するか不明なら確認先候補を出して止める |
| Risk Review | [Architecture Quality Gate](../../personas/architecture-quality-gate.md), [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | evidence, impact, constraints | risk list, stop conditions | security、secret、external write は human approval |
| Communication | [Brand Voice Reviewer](../../personas/brand-voice-reviewer.md) | audience, decision, risk | Slack / Backlog / proposal draft | 相手に出す文面は事実と依頼を分ける |
| Next Action | [Delivery Lead](../../personas/delivery-lead.md) | all notes | next action, owner, due date, fallback | 判断できない場合は必要な追加証跡を明記する |

## Output Contract

- 相談結果は、判断、確認先、根拠、次アクションに分ける。
- 重要な助言では、どの evidence を再確認すべきかを書く。
- private source、顧客名、account ID、raw log は出力に含めない。
- 仕事上の助言は、具体的な next action または confirmation question で終える。

## Human Approval Gates

- 外部送信、Slack / Backlog / email 投稿
- cloud、DNS、secret、GitHub settings、customer-facing system の変更
- company name、person name、private URL を含む内容の転載

## References

- Team: [Project Advisory Team](../../personas/teams/project-advisory.md)
- Environment: [Project Advisory Environment](../../personas/environments/project-advisory.md)
- Public roles: [personas](../../personas/README.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Custom source routing: custom pack 側で提供する
