# ワークフロー

`workflows/` は skill を実行するための運用手順書を置く場所です。

ワークフローは、どの順番で確認し、どの persona が担当し、各ステップで何を成果物として出すかを定義します。

## 中核ワークフロー

| ワークフロー | チーム | 用途 |
|---|---|---|
| [editorial/technical-writing.md](editorial/technical-writing.md) | [技術文書作成チーム](../personas/teams/technical-writing.md) | 技術記事、README、設計メモ、公開用の技術文書 |
| [engineering/product-engineering-review.md](engineering/product-engineering-review.md) | [プロダクトエンジニアリングレビューチーム](../personas/teams/product-engineering-review.md) | 要件、UX、実装、設計、運用、安全性 review |
| [advisory/project-advisory.md](advisory/project-advisory.md) | [プロジェクト相談チーム](../personas/teams/project-advisory.md) | 業務相談、証跡整理、確認先、リスク、次アクション |

## 直行ワークフロー

中核ワークフローの途中から安全に開始できる場合だけ使う直行ワークフローです。

| ワークフロー | 用途 |
|---|---|
| [editorial/publication-review.md](editorial/publication-review.md) | 草稿がある状態から公開前ゲートを行う |
| [editorial/content-angle-research.md](editorial/content-angle-research.md) | 記事候補、切り口、読者価値、title / lead 素材を整理する |
| [editorial/article-drafting.md](editorial/article-drafting.md) | 選定済みテーマから パラグラフメモ、アウトライン、草稿を作る |
| [engineering/implementation-review.md](engineering/implementation-review.md) | diff や コード path がある状態から実装レビューを行う |
| [engineering/architecture-review.md](engineering/architecture-review.md) | 設計メモ や ADR がある状態から設計レビューを行う |
| [engineering/security-governance-review.md](engineering/security-governance-review.md) | secret、権限、公開安全性、AI 利用を確認する |
| [engineering/ops-readiness-review.md](engineering/ops-readiness-review.md) | リリース、監視、ログ、Runbook、rollback を確認する |
| [advisory/stakeholder-alignment.md](advisory/stakeholder-alignment.md) | 確認先、確認順、合意形成、説明方針を整理する |
| [advisory/meeting-action-review.md](advisory/meeting-action-review.md) | 会議メモ から決定事項、未決事項、TODO を整理する |
| [editorial/business-message-drafting.md](editorial/business-message-drafting.md) | Slack / メール / chat 1 通について、相手・状況・必要なアクションを聞き取り、草稿または添削案を出す |

## 配置ルール

- workflow は特定 project の local path に依存しない
- 公開用Core では著作権リスクのない ペルソナ / role名で書く
- 各 step には担当ペルソナ、入力、成果物、停止条件を書く
- secret、raw log、PDF本文、private URL は置かない
- project 固有の追加ルールは project repository 側、または Custom Pack 側に置く
