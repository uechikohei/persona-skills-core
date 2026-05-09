# Article Drafting Workflow

## Purpose

選定済みの技術記事テーマ、根拠、読者像から paragraph memo、outline、draft を作る。

## Inputs

- 採用済みテーマ、想定読者、記事の目的
- `Content Angle Note`、implementation note、diff、session note
- source references、検証結果、未確認事項
- brand / voice guide がある場合はその参照先

## Preconditions

テーマ、読者、根拠が揃っていない場合は開始しない。候補化から必要な場合は [technical-writing](technical-writing.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Draft Scope | [Intake PM](../../personas/intake-pm.md) | request, selected angle | draft scope, constraints | 読者、目的、公開範囲が不明なら確認する |
| Evidence Map | [Evidence Organizer](../../personas/evidence-organizer.md) | notes, diff, references | `Evidence Map` | 根拠不足なら draft へ進めない |
| Reader Fit | [Reader Pulse Reviewer](../../personas/reader-pulse-reviewer.md) | angle, reader assumptions | `Reader Pulse Note` | 読者前提がずれているなら scope へ戻す |
| Paragraph Memo | [Technical Writer](../../personas/technical-writer.md) | evidence, reader note | paragraph memo | 1 paragraph 1 topic になっていない場合は修正する |
| Outline | [Technical Writer](../../personas/technical-writer.md) | paragraph memo | outline | title / lead の約束が本文で回収できるか確認する |
| Draft | [Technical Writer](../../personas/technical-writer.md) | outline, evidence | draft, unresolved questions | 未検証事項を断定しない |
| Handoff | [Delivery Lead](../../personas/delivery-lead.md) | draft, unresolved questions | next review path | 公開前は publication-review へ送る |

## Output Contract

- paragraph memo、outline、draft、unresolved questions を分ける
- 技術主張は source reference または検証結果に結びつける
- draft に private source、raw log、private URL を入れない
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- repo へ draft を書き込むとき
- external write、push、publish
- private source 由来の内容を公開用に一般化するとき

## References

- Parent workflow: [technical-writing.md](technical-writing.md)
- Publication review: [publication-review.md](publication-review.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
