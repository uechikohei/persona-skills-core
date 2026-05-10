# セキュリティ / ガバナンスレビュー ワークフロー

## 目的

secret、権限、公開安全性、AI 利用、著作権、private source の扱いを 焦点を絞ったレビューとして確認する。

## 入力

- レビュー対象の草稿、diff、workflow、tool、source handling 方針
- ソース扱いポリシー、データ分類、公開範囲
- 承認状態、媒体ルール、組織ルール

## 前提条件

扱う情報、出力先、公開範囲が分からない場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 範囲整理 | [受付PM](../../personas/intake-pm.md) | 依頼, 対象, 公開範囲 | security レビュー範囲 | データ分類 が不明なら確認する |
| ソース境界 | [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | 対象, ソース扱いポリシー | 許可 / 不許可のソース扱い | secret、raw log、private URL 混入なら stop |
| 権限レビュー | [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | tool, workflow, external actions | 権限に関する指摘 | 外部書き込み や 破壊的操作 は approval gate を要求する |
| 悪用 / 公開安全性 | [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | 出力, 公開範囲 | 公開安全性の指摘 | 悪用余地や公開リスクが高い場合は `human_required` |
| 文面整理 | [ブランド文体レビュアー](../../personas/brand-voice-reviewer.md), [関係者整理担当](../../personas/stakeholder-mapper.md) | 指摘, audience | 安全な文面、確認経路 | 関係者確認が必要なら公開判断へ進めない |
| 判定 | [進行責任者](../../personas/delivery-lead.md) | 指摘, 承認状態 | `リスク台帳`, next action | 未解決の高リスク があれば GO にしない |

## 出力契約

- `リスク台帳` を出す
- リスク、影響、必須修正、人間承認ポイント を分ける
- legal / contract / policy の最終判断を AI だけで断定しない
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- 外部書き込み、cloud変更、secret変更
- private source の転記、公開 repository への追加
- legal、contract、company rule、personal data、secret に関わる判断

## 参照先

- 親ワークフロー: [product-engineering-review.md](product-engineering-review.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- Publication review tool: [tools/publication-review](../../tools/publication-review/README.md)
- 公開用役割: [personas](../../personas/README.md)
