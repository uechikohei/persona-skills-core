# スキル

`skills/` は Codex / Claude Code から見える入口です。

スキルは作業本体を抱えません。ユーザー依頼を受け、対応するワークフローを選び、必要なペルソナ / 参照へ接続します。

## 中核スキル

| スキル | 概要 | 接続先 |
|---|---|---|
| [technical-writing](technical-writing/SKILL.md) | 技術記事、README、設計メモ、公開用技術文書の候補化、構成、草稿、公開前確認を進める | `workflows/editorial/technical-writing.md`, `personas/teams/technical-writing.md` |
| [product-engineering-review](product-engineering-review/SKILL.md) | 要件、UX、実装、設計、運用、安全性をまとめて確認する | `workflows/engineering/product-engineering-review.md`, `personas/teams/product-engineering-review.md` |
| [project-advisory](project-advisory/SKILL.md) | 業務プロジェクトの進め方、証跡整理、確認先、リスク、次アクションを整理する | `workflows/advisory/project-advisory.md`, `personas/teams/project-advisory.md` |

## 直行スキル

中核スキルの途中から安全に開始できる場合だけ使う直行入口です。

| スキル | 概要 | 接続先 |
|---|---|---|
| [publication-review](publication-review/SKILL.md) | 草稿や提案を、根拠、技術妥当性、文体、公開安全性の観点で確認する | `workflows/editorial/publication-review.md` |
| [content-angle-research](content-angle-research/SKILL.md) | 技術記事や公開物の候補、切り口、読者価値、title / lead 素材を整理する | `workflows/editorial/content-angle-research.md` |
| [article-drafting](article-drafting/SKILL.md) | 選定済みテーマ、根拠、読者像から paragraph memo、outline、draft を作る | `workflows/editorial/article-drafting.md` |
| [implementation-review](implementation-review/SKILL.md) | コード差分、責務分離、命名、エラー処理、テスト、保守性を focused review する | `workflows/engineering/implementation-review.md` |
| [architecture-review](architecture-review/SKILL.md) | 設計判断、component 境界、品質特性、コスト、長期負債、ADR 候補を確認する | `workflows/engineering/architecture-review.md` |
| [security-governance-review](security-governance-review/SKILL.md) | secret、権限、公開安全性、AI利用、著作権、private source の扱いを確認する | `workflows/engineering/security-governance-review.md` |
| [ops-readiness-review](ops-readiness-review/SKILL.md) | リリース、監視、ログ、Runbook、SLO、rollback、handoff を確認する | `workflows/engineering/ops-readiness-review.md` |
| [stakeholder-alignment](stakeholder-alignment/SKILL.md) | 確認先、確認順、合意形成、期待値調整、説明方針を整理する | `workflows/advisory/stakeholder-alignment.md` |
| [meeting-action-review](meeting-action-review/SKILL.md) | meeting note、review thread、handoff から決定事項、未決事項、TODO、確認先を整理する | `workflows/advisory/meeting-action-review.md` |
| [business-message-drafting](business-message-drafting/SKILL.md) | Slack / メール / chat 1 通について、相手・状況・必要なアクションを聞き取り、結論先出し・事実意見分離・配慮表現を整えた草稿または添削案を出す | `workflows/editorial/business-message-drafting.md` |

## 配置ルール

- skill は「いつ起動するか」と「どの workflow を読むか」を定義する
- core skill は対応する team / 進行環境 も読む
- workflow の手順を skill に重複させない
- persona 本文を skill ごとに重複させない
- local path、raw log、PDF本文、secret は skill に書かない
- Custom Pack persona、進行環境、ソース参照ルーティングは Custom Pack 側に置く
