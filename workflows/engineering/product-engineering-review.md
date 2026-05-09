# Product Engineering Review Workflow

## Purpose

要件、UX、実装、設計、運用、安全性を、persona-driven なレビュー手順として整理する。

## Inputs

- ユーザー依頼、issue、PR、design doc、ADR、handoff
- 対象 repository、Git diff、CI output、関連ログ
- 制約、期限、承認条件、公開範囲

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Intake | [Intake PM](../../personas/intake-pm.md) | user request, source context | `Problem Statement`, open questions | 目的や成功条件が不明なら確認で止める |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | repo, diff, docs, CI | `Evidence Map` | 証跡不足なら推測で進めず不足を明記する |
| Product Fit | [Product UX Designer](../../personas/product-ux-designer.md) | problem, users, workflow | `User Flow`, `Acceptance Criteria`, UX risks | 利用者価値が不明なら Intake へ戻す |
| Scope | [Product Engineer](../../personas/product-engineer.md) | acceptance criteria, constraints | `Implementation Slice`, validation plan | 変更範囲が大きすぎるなら分割する |
| Implementation Review | [Implementation Reviewer](../../personas/implementation-reviewer.md) | diff, code, tests | `Implementation Review Note` | bug、missing test、責務混在があれば修正対象にする |
| Architecture Gate | [Architecture Quality Gate](../../personas/architecture-quality-gate.md) | design, code structure, tradeoffs | `Quality Gate`, ADR candidates | 品質特性や境界が曖昧なら設計判断を記録する |
| Ops Readiness | [Ops Readiness Reviewer](../../personas/ops-readiness-reviewer.md) | release path, logs, runbook | `Ops Readiness Note` | 調査導線や rollback がないなら release 前に止める |
| Security / Governance | [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | permissions, data, publication scope | `Risk Register`, safety gate | secret、権限、公開安全性リスクがあれば human approval |
| Stakeholder | [Stakeholder Mapper](../../personas/stakeholder-mapper.md) | decision, risk, rollout | `Stakeholder Map`, confirmation path | external write や関係者承認が必要なら止める |
| Delivery Decision | [Delivery Lead](../../personas/delivery-lead.md) | review notes, tests, risks | GO / NO-GO, next action | 未解決リスクを明示して完了する |

## Output Contract

- Findings は bug、risk、missing test、open question を優先する。
- `[事実]` `[推測]` `[未検証]` を使い分ける。
- 設計判断は tradeoff と採用理由を残す。
- 必要に応じて次の実装単位、追加テスト、ADR 候補を出す。

## Human Approval Gates

- destructive change、external write、cloud change、secret change
- public release、security-sensitive change
- 仕様や責任分界を変える判断
- 修正範囲が当初依頼を超える場合

## References

- Team: [Product Engineering Review Team](../../personas/teams/product-engineering-review.md)
- Environment: [Product Engineering Review Environment](../../personas/environments/product-engineering-review.md)
- Public roles: [personas](../../personas/README.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Custom source routing: custom pack 側で提供する
