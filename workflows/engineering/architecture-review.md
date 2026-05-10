# 設計レビュー ワークフロー

## 目的

設計判断、コンポーネント境界、品質特性、コスト、長期負債、ADR 候補を焦点を絞ったレビューとして確認する。

## 入力

- design doc、ADR、repository layout、workflow、移行案
- 制約、品質特性、運用要件、公開範囲
- 関連する Git diff、issue、引き継ぎ

## 前提条件

設計として何を判断したいか不明な場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 判断枠組み | [受付PM](../../personas/intake-pm.md) | 依頼, design context | 判断する問い、制約 | 判断対象と制約が不明なら確認する |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | docs, repo, ADR, diff | `根拠マップ` | 根拠不足なら `[未検証]` を明記する |
| 境界レビュー | [設計品質ゲート担当](../../personas/architecture-quality-gate.md) | layout, components, responsibilities | 境界に関する指摘 | runtime / reference / tool / workflow の混在を指摘する |
| トレードオフレビュー | [設計品質ゲート担当](../../personas/architecture-quality-gate.md) | 制約, 品質特性 | `トレードオフメモ` | 採用理由と捨てるものが曖昧なら 再作業 |
| 実装影響 | [実装レビュアー](../../personas/implementation-reviewer.md) | tradeoff, コード paths | 実装リスク | 実装変更が必要なら next slice を出す |
| 運用影響 | [運用準備レビュアー](../../personas/ops-readiness-reviewer.md) | リリース経路, observability | 運用リスク | 調査性や rollback がないなら release 前に止める |
| ADR判断 | [進行責任者](../../personas/delivery-lead.md) | 指摘, tradeoff | ADR候補、次アクション | 判断が大きい場合は ADR に残す |

## 出力契約

- 採用案、却下案、保留案を分ける
- tradeoff、品質特性、影響範囲、migration cost を明示する
- ADR が必要な場合は、context、decision、consequence を短く出す
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- 仕様や責任分界を変える判断
- public / private 境界、security-sensitive change
- 修正範囲が当初依頼を超える場合

## 参照先

- 親ワークフロー: [product-engineering-review.md](product-engineering-review.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
