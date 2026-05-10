# 公開前レビュー ワークフロー

## 目的

公開前の技術文書、記事、README、proposal を、根拠、技術妥当性、文体、公開安全性のゲートで確認する。

## 入力

- レビュー対象の草稿、または 草稿path
- 読者、公開先、公開範囲、媒体ルール
- 検証結果、source 参照、未確認事項
- brand / voice guide がある場合はその参照先

## 前提条件

草稿がない場合は開始しない。候補化や構成から必要な場合は [technical-writing](technical-writing.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 受付 | [受付PM](../../personas/intake-pm.md) | 依頼, 草稿, 公開先 | レビュー範囲, 未解決質問 | 公開先、読者、草稿 状態が不明なら確認で止める |
| 根拠確認 | [根拠整理担当](../../personas/evidence-organizer.md) | 草稿, 参照, 検証メモ | `根拠マップ` | 根拠不足、raw log 混入、未検証断定があれば 再作業 |
| 編集ゲート | [テクニカルライター](../../personas/technical-writer.md), [ブランド文体レビュアー](../../personas/brand-voice-reviewer.md) | 草稿, 読者, ブランドガイド | 編集上の指摘 | title / lead の約束を本文で回収できない場合は 再作業 |
| 技術ゲート | [実装レビュアー](../../personas/implementation-reviewer.md), [運用準備レビュアー](../../personas/ops-readiness-reviewer.md) | 草稿, コード, コマンド, 現在の事実 | 技術上の指摘 | 技術主張、手順、前提条件に重大な不備があれば 再作業 |
| 安全性ゲート | [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | 草稿, ソース扱いポリシー, 公開範囲 | 安全性の指摘 | secret、private source、個人情報、契約リスクがあれば `human_required` |
| 判定 | [公開判定レビュアー](../../personas/publication-gate-reviewer.md), [進行責任者](../../personas/delivery-lead.md) | all 指摘 | `公開前レビュー記録` | 判定が `rework` / `human_required` なら公開しない |

## 出力契約

- 最終出力は `公開前レビュー記録` にする
- decision は `ok` / `conditional` / `rework` / `human_required` のいずれかにする
- 修正必須、任意改善、確認待ちを分ける
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- public repository への write、push、publish
- `conditional` または `human_required` の公開判断
- legal、contract、company rule、personal data、secret に関わる判断

## 参照先

- 親ワークフロー: [technical-writing.md](technical-writing.md)
- レビューchecklist: [tools/publication-review](../../tools/publication-review/README.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
