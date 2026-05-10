# スキル

`skills/` は Codex / Claude Code から見える入口です。

スキルは作業本体を抱えません。ユーザー依頼を受け、対応するワークフローを選び、必要なペルソナ / 参照へ接続します。

## 中核スキル

| スキル | 接続先 |
|---|---|
| [technical-writing](technical-writing/SKILL.md) | `workflows/editorial/technical-writing.md`, `personas/teams/technical-writing.md` |
| [product-engineering-review](product-engineering-review/SKILL.md) | `workflows/engineering/product-engineering-review.md`, `personas/teams/product-engineering-review.md` |
| [project-advisory](project-advisory/SKILL.md) | `workflows/advisory/project-advisory.md`, `personas/teams/project-advisory.md` |

## 直行スキル

中核スキルの途中から安全に開始できる場合だけ使う直行入口です。

| スキル | 接続先 |
|---|---|
| [publication-review](publication-review/SKILL.md) | `workflows/editorial/publication-review.md` |
| [content-angle-research](content-angle-research/SKILL.md) | `workflows/editorial/content-angle-research.md` |
| [article-drafting](article-drafting/SKILL.md) | `workflows/editorial/article-drafting.md` |
| [implementation-review](implementation-review/SKILL.md) | `workflows/engineering/implementation-review.md` |
| [architecture-review](architecture-review/SKILL.md) | `workflows/engineering/architecture-review.md` |
| [security-governance-review](security-governance-review/SKILL.md) | `workflows/engineering/security-governance-review.md` |
| [ops-readiness-review](ops-readiness-review/SKILL.md) | `workflows/engineering/ops-readiness-review.md` |
| [stakeholder-alignment](stakeholder-alignment/SKILL.md) | `workflows/advisory/stakeholder-alignment.md` |
| [meeting-action-review](meeting-action-review/SKILL.md) | `workflows/advisory/meeting-action-review.md` |

## 配置ルール

- skill は「いつ起動するか」と「どの workflow を読むか」を定義する
- core skill は対応する team / 進行環境 も読む
- workflow の手順を skill に重複させない
- persona 本文を skill ごとに重複させない
- local path、raw log、PDF本文、secret は skill に書かない
- Custom Pack persona、進行環境、ソース参照ルーティングは Custom Pack 側に置く
