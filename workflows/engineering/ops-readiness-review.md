# 運用準備レビュー ワークフロー

## 目的

リリース、監視、ログ、Runbook、SLO、rollback、引き継ぎを焦点を絞ったレビューとして確認する。

## 入力

- deployment plan、runbook、monitoring config、log、incident note
- Git diff、CI 出力、release note、引き継ぎ
- 運用者、確認先、rollback path、post-release check

## 前提条件

運用対象や リリース経路 が不明な場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 範囲整理 | [受付PM](../../personas/intake-pm.md) | 依頼, リリース文脈 | ops レビュー範囲 | 対象 system と リリース経路 が不明なら確認する |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | runbook, log, CI, configs | `根拠マップ` | private log は ソース扱いポリシーに従って扱う |
| 監視・観測性 | [運用準備レビュアー](../../personas/ops-readiness-reviewer.md) | ログ, メトリクス, アラート | O11y指摘 | アラートが行動不能なら 再作業 |
| Runbook | [運用準備レビュアー](../../personas/ops-readiness-reviewer.md) | runbook, 失敗モード | `Runbook TODO` | rollback、retry、escalation がないなら release 前に止める |
| リリースリスク | [設計品質ゲート担当](../../personas/architecture-quality-gate.md) | 指摘, 制約 | release risks | 設計判断が必要なら ADR 候補へ送る |
| 引き継ぎ | [関係者整理担当](../../personas/stakeholder-mapper.md), [進行責任者](../../personas/delivery-lead.md) | 指摘, 担当者 | 確認経路, next action | 利用者向け 影響 がある場合は人間承認|

## 出力契約

- `運用準備メモ` を出す
- 監視、ログ、Runbook、rollback、post-release check を分ける
- 誰が何を見て、いつ判断するかを明示する
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- cloud変更、利用者向け system、外部書き込み
- rollback / release の実行
- incident や private log の転記

## 参照先

- 親ワークフロー: [product-engineering-review.md](product-engineering-review.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
