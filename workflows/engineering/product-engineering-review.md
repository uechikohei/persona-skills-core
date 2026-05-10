# プロダクトエンジニアリングレビュー ワークフロー

## 目的

要件、UX、実装、設計、運用、安全性を、ペルソナ駆動のレビュー手順として整理する。

## 入力

- ユーザー依頼、issue、PR、design doc、ADR、引き継ぎ
- 対象 repository、Git diff、CI 出力、関連ログ
- 制約、期限、承認条件、公開範囲

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 受付 | [受付PM](../../personas/intake-pm.md) | user 依頼, ソース文脈 | `問題定義`, 未解決質問 | 目的や成功条件が不明なら確認で止める |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | repo, diff, docs, CI | `根拠マップ` | 証跡不足なら推測で進めず不足を明記する |
| プロダクト適合 | [プロダクトUXデザイナー](../../personas/product-ux-designer.md) | problem, users, workflow | `ユーザーフロー`, `受け入れ条件`, UXリスク | 利用者価値が不明なら Intake へ戻す |
| 範囲整理 | [プロダクトエンジニア](../../personas/product-engineer.md) | acceptance criteria, 制約 | `実装単位`, 検証計画 | 変更範囲が大きすぎるなら分割する |
| 実装レビュー | [実装レビュアー](../../personas/implementation-reviewer.md) | diff, コード, tests | `実装レビューメモ` | bug、missing test、責務混在があれば修正対象にする |
| 設計品質ゲート | [設計品質ゲート担当](../../personas/architecture-quality-gate.md) | design, コード structure, tradeoffs | `品質ゲート`, ADR候補 | 品質特性や境界が曖昧なら設計判断を記録する |
| 運用準備 | [運用準備レビュアー](../../personas/ops-readiness-reviewer.md) | リリース経路, log, runbook | `運用準備メモ` | 調査導線や rollback がないなら release 前に止める |
| セキュリティ / ガバナンス | [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | permissions, data, 公開範囲 | `リスク台帳`, 安全性ゲート | secret、権限、公開安全性リスクがあれば人間承認|
| 関係者整理 | [関係者整理担当](../../personas/stakeholder-mapper.md) | decision, risk, rollout | `関係者マップ`, 確認経路 | 外部書き込み や関係者承認が必要なら止める |
| 提出判断 | [進行責任者](../../personas/delivery-lead.md) | レビューメモ, tests, risks | GO / NO-GO、次アクション | 未解決リスクを明示して完了する |

## 出力契約

- 指摘 は bug、risk、missing test、open question を優先する。
- `[事実]` `[推測]` `[未検証]` を使い分ける。
- 設計判断は tradeoff と採用理由を残す。
- 必要に応じて次の実装単位、追加テスト、ADR 候補を出す。

## 人間承認が必要な操作

- 破壊的変更、外部書き込み、cloud変更、secret変更
- 公開、security-sensitive change
- 仕様や責任分界を変える判断
- 修正範囲が当初依頼を超える場合

## 参照先

- チーム: [プロダクトエンジニアリングレビューチーム](../../personas/teams/product-engineering-review.md)
- 進行環境: [プロダクトエンジニアリングレビューの進行環境](../../personas/environments/product-engineering-review.md)
- 公開用役割: [personas](../../personas/README.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- Custom Pack のソース参照ルーティング: Custom Pack 側で提供する
