# 記事切り口調査 ワークフロー

## 目的

技術記事や公開物の候補、切り口、読者価値、title / lead 素材を整理する。

## 入力

- session note、implementation note、草稿 seed、調査テーマ
- 既存記事一覧、読者像、公開範囲
- market signal、検索語、SNS / RSS seed

## 前提条件

seed、読者、公開範囲が分からない場合は開始しない。目的整理から必要な場合は [technical-writing](technical-writing.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 受付 | [受付PM](../../personas/intake-pm.md) | 依頼, seed | 調査範囲, 未解決質問 | 読者、公開範囲、目的が不明なら確認する |
| 根拠 / 既存情報確認 | [根拠整理担当](../../personas/evidence-organizer.md) | メモ, 既存情報, 参照 | ソースマップ、候補の種 | raw log や private source をそのまま使わない |
| 切り口候補 | [記事切り口設計担当](../../personas/content-angle-strategist.md) | seed, reader, 既存情報 | `切り口メモ` | 根拠が弱い候補は保留にする |
| 読者適合 | [読者観点レビュアー](../../personas/reader-pulse-reviewer.md) | candidates, reader 前提 | `読者観点メモ` | title / lead が本文価値とずれるなら戻す |
| 選定 | [進行責任者](../../personas/delivery-lead.md) | candidates, メモ | 推奨候補、判断依頼 | 草稿 対象は human decision を待つ |

## 出力契約

- 採用候補、保留候補、没候補を分ける
- 各候補に読者、約束する価値、根拠、未確認事項を添える
- title / lead は本文で回収できる範囲にする
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- 草稿 対象候補を選ぶとき
- Web 検索や外部 API 収集を行うとき
- private source 由来の内容を公開候補にするか判断するとき

## 参照先

- 親ワークフロー: [technical-writing.md](technical-writing.md)
- 草稿作成ワークフロー: [article-drafting.md](article-drafting.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- Custom Pack のソース参照ルーティング: Custom Pack 側で提供する
- 公開用役割: [personas](../../personas/README.md)
