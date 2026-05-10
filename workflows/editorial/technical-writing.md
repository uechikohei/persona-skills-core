# 技術文書作成 ワークフロー

## 目的

技術記事、README、設計メモ、公開用の技術文書を、候補化、構成、草稿、レビュー、公開前ゲートまで進める。

## 入力

- ユーザー依頼、記事 seed、implementation note、session note
- 対象読者、公開範囲、記事の目的
- 既存記事一覧、参考資料、検証済み事実
- brand / voice guide がある場合はその参照先

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 受付 | [受付PM](../../personas/intake-pm.md) | user 依頼, seed | `受付メモ`, 未解決質問 | 読者、テーマ、公開範囲が不明なら確認で止める |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | メモ, repository, 参照 | `根拠マップ`, 事実 / 推測 / 未検証の要約 | raw log、secret、private source を本文へ持ち込まない |
| Angle | [記事切り口設計担当](../../personas/content-angle-strategist.md) | intake, 根拠, 既存情報 | `切り口メモ`, title / lead候補 | 候補選定が必要ならユーザー判断を待つ |
| 読者適合 | [読者観点レビュアー](../../personas/reader-pulse-reviewer.md) | angle, reader 前提 | `読者観点メモ` | 読者前提がずれているなら angle へ戻す |
| Structure | [テクニカルライター](../../personas/technical-writer.md) | 選定した切り口, 根拠 | パラグラフメモ, アウトライン | 根拠不足なら Evidence へ戻す |
| 草稿 | [テクニカルライター](../../personas/technical-writer.md) | アウトライン, 参照 | 草稿、未解決事項 | 草稿 開始の承認が必要な場合は止める |
| Technical Review | [実装レビュアー](../../personas/implementation-reviewer.md) | 草稿, コード, コマンド | `実装レビューメモ` | 技術主張に修正必須があれば Draft へ戻す |
| Ops / Security Review | [運用準備レビュアー](../../personas/ops-readiness-reviewer.md), [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | 草稿, リスク文脈 | 運用 / セキュリティメモ | 運用、権限、公開安全性のリスクがあれば Draft へ戻す |
| 文体適合 | [ブランド文体レビュアー](../../personas/brand-voice-reviewer.md) | 草稿, ブランドガイド | `文体適合メモ`, 修正草稿 | 意味を変える修正はユーザー確認へ回す |
| 公開判定 | [公開判定レビュアー](../../personas/publication-gate-reviewer.md) | 最終草稿, レビューメモ | `公開前レビュー記録` | 判定が `rework` / `human_required` なら公開しない |
| 提出 | [進行責任者](../../personas/delivery-lead.md) | 最終草稿, gate result | 提出メモ, next action | repo write、push、publish は人間承認が必要 |

## 出力契約

- 途中成果物では、事実、推測、未検証を分ける。
- 草稿 には、本文で回収できない title / lead の約束を入れない。
- 公開前には `公開前レビュー記録` を残す。
- private source 由来の情報は一般化し、raw log や private URL を転載しない。

## 人間承認が必要な操作

- 候補から 草稿 対象を選ぶとき
- repo へ 草稿を書き込むとき
- 外部書き込み、push、publish を行うとき
- `公開前レビュー記録` が `conditional` または `human_required` のとき

## 参照先

- チーム: [技術文書作成チーム](../../personas/teams/technical-writing.md)
- 進行環境: [技術文書作成の進行環境](../../personas/environments/technical-writing.md)
- 公開用役割: [personas](../../personas/README.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- Custom Pack のソース参照ルーティング: Custom Pack 側で提供する
