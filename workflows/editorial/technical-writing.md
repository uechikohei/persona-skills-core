# Technical Writing Workflow

## Purpose

技術記事、README、設計メモ、公開用の技術文書を、候補化、構成、草稿、レビュー、公開前 gate まで進める。

## Inputs

- ユーザー依頼、記事 seed、implementation note、session note
- 対象読者、公開範囲、記事の目的
- 既存記事 inventory、参考資料、検証済み事実
- brand / voice guide がある場合はその参照先

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Intake | [Intake PM](../../personas/intake-pm.md) | user request, seed | `Intake Note`, open questions | 読者、テーマ、公開範囲が不明なら確認で止める |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | notes, repository, references | `Evidence Map`, fact / inference / unverified summary | raw log、secret、private source を本文へ持ち込まない |
| Angle | [Content Angle Strategist](../../personas/content-angle-strategist.md) | intake, evidence, inventory | `Content Angle Note`, title / lead candidates | 候補選定が必要ならユーザー判断を待つ |
| Reader Fit | [Reader Pulse Reviewer](../../personas/reader-pulse-reviewer.md) | angle, reader assumptions | `Reader Pulse Note` | 読者前提がずれているなら angle へ戻す |
| Structure | [Technical Writer](../../personas/technical-writer.md) | selected angle, evidence | paragraph memo, outline | 根拠不足なら Evidence へ戻す |
| Draft | [Technical Writer](../../personas/technical-writer.md) | outline, references | draft, unresolved questions | draft 開始の承認が必要な場合は止める |
| Technical Review | [Implementation Reviewer](../../personas/implementation-reviewer.md) | draft, code, commands | `Implementation Review Note` | 技術主張に修正必須があれば Draft へ戻す |
| Ops / Security Review | [Ops Readiness Reviewer](../../personas/ops-readiness-reviewer.md), [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | draft, risk context | ops / security notes | 運用、権限、公開安全性のリスクがあれば Draft へ戻す |
| Voice Fit | [Brand Voice Reviewer](../../personas/brand-voice-reviewer.md) | draft, brand guide | `Voice-Fit Note`, edited draft | 意味を変える修正はユーザー確認へ回す |
| Publication Gate | [Publication Gate Reviewer](../../personas/publication-gate-reviewer.md) | final draft, review notes | `Publication Review Record` | decision が `rework` / `human_required` なら公開しない |
| Delivery | [Delivery Lead](../../personas/delivery-lead.md) | final draft, gate result | delivery note, next action | repo write、push、publish は人間承認が必要 |

## Output Contract

- 途中成果物では、事実、推測、未検証を分ける。
- draft には、本文で回収できない title / lead の約束を入れない。
- 公開前には `Publication Review Record` を残す。
- private source 由来の情報は一般化し、raw log や private URL を転載しない。

## Human Approval Gates

- 候補から draft 対象を選ぶとき
- repo へ draft を書き込むとき
- external write、push、publish を行うとき
- `Publication Review Record` が `conditional` または `human_required` のとき

## References

- Team: [Technical Writing Team](../../personas/teams/technical-writing.md)
- Environment: [Technical Writing Environment](../../personas/environments/technical-writing.md)
- Public roles: [personas](../../personas/README.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Custom source routing: custom pack 側で提供する
