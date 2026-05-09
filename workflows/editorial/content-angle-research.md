# Content Angle Research Workflow

## Purpose

技術記事や公開物の候補、切り口、読者価値、title / lead 素材を整理する。

## Inputs

- session note、implementation note、draft seed、調査テーマ
- 既存記事 inventory、読者像、公開範囲
- market signal、検索語、SNS / RSS seed

## Preconditions

seed、読者、公開範囲が分からない場合は開始しない。目的整理から必要な場合は [technical-writing](technical-writing.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Intake | [Intake PM](../../personas/intake-pm.md) | request, seed | research scope, open questions | 読者、公開範囲、目的が不明なら確認する |
| Evidence / Inventory | [Evidence Organizer](../../personas/evidence-organizer.md) | notes, inventory, references | source map, candidate seed | raw log や private source をそのまま使わない |
| Angle Candidates | [Content Angle Strategist](../../personas/content-angle-strategist.md) | seed, reader, inventory | `Content Angle Note` | 根拠が弱い候補は保留にする |
| Reader Fit | [Reader Pulse Reviewer](../../personas/reader-pulse-reviewer.md) | candidates, reader assumptions | `Reader Pulse Note` | title / lead が本文価値とずれるなら戻す |
| Selection | [Delivery Lead](../../personas/delivery-lead.md) | candidates, notes | recommended candidates, decision request | draft 対象は human decision を待つ |

## Output Contract

- 採用候補、保留候補、没候補を分ける
- 各候補に読者、約束する価値、根拠、未確認事項を添える
- title / lead は本文で回収できる範囲にする
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- draft 対象候補を選ぶとき
- Web 検索や外部 API 収集を行うとき
- private source 由来の内容を公開候補にするか判断するとき

## References

- Parent workflow: [technical-writing.md](technical-writing.md)
- Drafting workflow: [article-drafting.md](article-drafting.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Custom source routing: custom pack 側で提供する
- Public roles: [personas](../../personas/README.md)
