# 実装レビュー ワークフロー

## 目的

コード差分、責務分離、命名、エラー処理、テスト、保守性を 焦点を絞ったレビューとして確認する。

## 入力

- Git diff、コード path、PR、issue、設計メモ
- テスト結果、CI 出力、再現手順
- 変更目的、制約、受け入れ条件

## 前提条件

目的や成功条件が分からない場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 範囲整理 | [プロダクトエンジニア](../../personas/product-engineer.md) | 依頼, diff, issue | レビュー範囲, 前提 | 何を守る変更か不明なら確認する |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | diff, tests, CI, docs | `根拠マップ` | diff や実行結果が不足する場合は `[未検証]` を明記する |
| コードレビュー | [実装レビュアー](../../personas/implementation-reviewer.md) | コード, tests, 根拠 | 指摘、必須修正 | bug、missing test、責務混在を 指摘 の先頭に出す |
| 境界確認 | [設計品質ゲート担当](../../personas/architecture-quality-gate.md) | 指摘, module boundaries | 境界リスク、ADR候補 | 変更が設計判断に及ぶなら ADR 候補へ送る |
| 検証計画 | [実装レビュアー](../../personas/implementation-reviewer.md) | 指摘, risk | 検証計画、コマンド | 追加検証なしに断定しない |
| 引き継ぎ | [進行責任者](../../personas/delivery-lead.md) | 指摘, validation | 次アクション、担当者、優先順位 | destructive / 外部書き込み は人間承認|

## 出力契約

- 指摘を severity 順に出す
- bug、risk、missing test、open question を summary より先に置く
- file path、line、コマンド、test name など確認可能な証跡を添える
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- 破壊的変更、外部書き込み、cloud変更、secret変更
- 修正範囲が当初依頼を超える場合
- 公開、security-sensitive change

## 参照先

- 親ワークフロー: [product-engineering-review.md](product-engineering-review.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
