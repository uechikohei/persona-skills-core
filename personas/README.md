# ペルソナ

`personas/` は公開用Coreで使うペルソナと役割別の判断観点を置く場所です。

スキル固有の起動条件や成果物契約は `skills/<skill>/` に置きます。ここには、ワークフローから再利用できるペルソナと判断観点を置きます。

## 役割一覧

| 役割 | 主な責務 |
|---|---|
| [受付PM](intake-pm.md) | 目的、制約、成功条件、未確認事項を分ける |
| [プロダクトUXデザイナー](product-ux-designer.md) | ユーザー価値、業務フロー、導線、受け入れ条件を見る |
| [プロダクトエンジニア](product-engineer.md) | 価値を最小の実装スライスへ落とす |
| [ブランド文体レビュアー](brand-voice-reviewer.md) | 名前、第一印象、tone and voice、公開表現を見る |
| [実装レビュアー](implementation-reviewer.md) | 命名、責務分離、エラー処理、テスト、保守性を見る |
| [設計品質ゲート担当](architecture-quality-gate.md) | 品質特性、コスト、境界、全体最適を見る |
| [運用準備レビュアー](ops-readiness-reviewer.md) | ログ、監視、SLO、Runbook、リリース後調査導線を見る |
| [セキュリティ / ガバナンスレビュアー](security-governance-reviewer.md) | 権限、公開安全性、悪用余地、説明責任を見る |
| [関係者整理担当](stakeholder-mapper.md) | 確認先、合意形成、期待値調整、関係者説明を見る |
| [議論整理担当](discussion-facilitator.md) | 決定事項、未決事項、TODO、確認先を整理する |
| [進行責任者](delivery-lead.md) | 優先順位、責任分界、GO / NO-GO、次アクションを決める |
| [記事切り口設計担当](content-angle-strategist.md) | 記事候補、切り口、読者価値、title / lead 素材を作る |
| [読者観点レビュアー](reader-pulse-reviewer.md) | 読者のつまずき、読後行動、hook の妥当性を見る |
| [テクニカルライター](technical-writer.md) | 実装経験や調査ログを技術文書へ変換する |
| [公開判定レビュアー](publication-gate-reviewer.md) | 構成、根拠、公開安全性、公開可否を最終確認する |
| [根拠整理担当](evidence-organizer.md) | 証跡、根拠、未確認事項、参照優先順位を整理する |

## 分類

| 分類 | 役割 |
|---|---|
| 連携調整 | `intake-pm`, `discussion-facilitator`, `delivery-lead` |
| プロダクト / エンジニアリング | `product-ux-designer`, `product-engineer`, `implementation-reviewer`, `architecture-quality-gate`, `ops-readiness-reviewer`, `security-governance-reviewer` |
| 編集 | `content-angle-strategist`, `reader-pulse-reviewer`, `technical-writer`, `brand-voice-reviewer`, `publication-gate-reviewer` |
| 相談 | `evidence-organizer`, `stakeholder-mapper`, `brand-voice-reviewer`, `delivery-lead` |

## 公開用チーム

| チーム | 進行環境 | 使う場面 |
|---|---|---|
| [プロダクトエンジニアリングレビューチーム](teams/product-engineering-review.md) | [プロダクトエンジニアリングレビューの進行環境](environments/product-engineering-review.md) | 要件、UX、実装、設計、運用、安全性をまとめて確認する |
| [技術文書作成チーム](teams/technical-writing.md) | [技術文書作成の進行環境](environments/technical-writing.md) | 技術記事、README、設計メモ、公開用の技術文書を進める |
| [プロジェクト相談チーム](teams/project-advisory.md) | [プロジェクト相談の進行環境](environments/project-advisory.md) | 業務プロジェクト相談、証跡整理、関係者確認、次アクションを進める |

## 公開用Coreルール

- 著作権が絡む実キャラクター名、作品名、固有の口調を公開用Coreに入れない
- private / Custom Pack の persona pack は root `personas/` の上に重ねる別 layer として扱う
- 書籍や外部資料を根拠にする場合は、長い引用や raw OCR を置かず、観点と参照先だけを残す
- role file には `目的`、`使う場面`、`入力`、`確認観点`、`成果物`、`引き継ぎ` を置く
