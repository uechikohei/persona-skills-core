# 記事草稿作成 ワークフロー

## 目的

選定済みの技術記事テーマ、根拠、読者像から パラグラフメモ、アウトライン、草稿を作る。

## 入力

- 採用済みテーマ、想定読者、記事の目的
- `切り口メモ`、implementation note、diff、session note
- source 参照、検証結果、未確認事項
- brand / voice guide がある場合はその参照先

## 前提条件

テーマ、読者、根拠が揃っていない場合は開始しない。候補化から必要な場合は [technical-writing](technical-writing.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 草稿範囲 | [受付PM](../../personas/intake-pm.md) | 依頼, 選定した切り口 | 草稿範囲、制約 | 読者、目的、公開範囲が不明なら確認する |
| 根拠マップ | [根拠整理担当](../../personas/evidence-organizer.md) | メモ, diff, 参照 | `根拠マップ` | 根拠不足なら 草稿 へ進めない |
| 読者適合 | [読者観点レビュアー](../../personas/reader-pulse-reviewer.md) | angle, reader 前提 | `読者観点メモ` | 読者前提がずれているなら scope へ戻す |
| パラグラフメモ | [テクニカルライター](../../personas/technical-writer.md) | 根拠, reader note | パラグラフメモ | 1 paragraph 1 topic になっていない場合は修正する |
| アウトライン | [テクニカルライター](../../personas/technical-writer.md) | パラグラフメモ | アウトライン | title / lead の約束が本文で回収できるか確認する |
| 草稿 | [テクニカルライター](../../personas/technical-writer.md) | アウトライン, 根拠 | 草稿、未解決事項 | 未検証事項を断定しない |
| 引き継ぎ | [進行責任者](../../personas/delivery-lead.md) | 草稿、未解決事項 | 次のレビュー経路 | 公開前は publication-review へ送る |

## 出力契約

- パラグラフメモ、アウトライン、草稿、unresolved questions を分ける
- 技術主張は ソース参照 または検証結果に結びつける
- 草稿 に private source、raw log、private URL を入れない
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- repo へ 草稿を書き込むとき
- 外部書き込み、push、publish
- private source 由来の内容を公開用に一般化するとき

## 参照先

- 親ワークフロー: [technical-writing.md](technical-writing.md)
- 公開前レビュー: [publication-review.md](publication-review.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
