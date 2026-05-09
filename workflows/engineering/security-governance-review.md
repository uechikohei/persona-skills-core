# Security Governance Review Workflow

## Purpose

secret、権限、公開安全性、AI 利用、著作権、private source の扱いを focused review として確認する。

## Inputs

- review 対象の draft、diff、workflow、tool、source handling 方針
- source policy、data classification、公開範囲
- approval state、媒体ルール、組織ルール

## Preconditions

扱う情報、出力先、公開範囲が分からない場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Scope | [Intake PM](../../personas/intake-pm.md) | request, target, publication scope | security review scope | data classification が不明なら確認する |
| Source Boundary | [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | target, source policy | allowed / disallowed source handling | secret、raw log、private URL 混入なら stop |
| Permission Review | [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | tool, workflow, external actions | permission findings | external write や destructive action は approval gate を要求する |
| Abuse / Public Safety | [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | output, publication scope | public safety findings | 悪用余地や公開リスクが高い場合は `human_required` |
| Communication | [Brand Voice Reviewer](../../personas/brand-voice-reviewer.md), [Stakeholder Mapper](../../personas/stakeholder-mapper.md) | findings, audience | safe wording, confirmation path | 関係者確認が必要なら公開判断へ進めない |
| Decision | [Delivery Lead](../../personas/delivery-lead.md) | findings, approval state | `Risk Register`, next action | unresolved high risk があれば GO にしない |

## Output Contract

- `Risk Register` を出す
- risk、impact、required fix、human approval point を分ける
- legal / contract / policy の最終判断を AI だけで断定しない
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- external write、cloud change、secret change
- private source の転記、公開 repository への追加
- legal、contract、company rule、personal data、secret に関わる判断

## References

- Parent workflow: [product-engineering-review.md](product-engineering-review.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Publication review tool: [tools/publication-review](../../tools/publication-review/README.md)
- Public roles: [personas](../../personas/README.md)
