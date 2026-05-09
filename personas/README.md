# Personas

`personas/` は clean core で使う persona / role lens を置く場所です。

Skill 固有の起動条件や成果物契約は `skills/<skill>/` に置きます。ここには、workflow から再利用できる persona と判断 lens を置きます。

## Role Index

| Role | 主な責務 |
|---|---|
| [Intake PM](intake-pm.md) | 目的、制約、成功条件、未確認事項を分ける |
| [Product UX Designer](product-ux-designer.md) | ユーザー価値、業務フロー、導線、受け入れ条件を見る |
| [Product Engineer](product-engineer.md) | 価値を最小の実装スライスへ落とす |
| [Brand Voice Reviewer](brand-voice-reviewer.md) | 名前、第一印象、tone and voice、公開表現を見る |
| [Implementation Reviewer](implementation-reviewer.md) | 命名、責務分離、エラー処理、テスト、保守性を見る |
| [Architecture Quality Gate](architecture-quality-gate.md) | 品質特性、コスト、境界、全体最適を見る |
| [Ops Readiness Reviewer](ops-readiness-reviewer.md) | ログ、監視、SLO、Runbook、リリース後調査導線を見る |
| [Security Governance Reviewer](security-governance-reviewer.md) | 権限、公開安全性、悪用余地、説明責任を見る |
| [Stakeholder Mapper](stakeholder-mapper.md) | 確認先、合意形成、期待値調整、関係者説明を見る |
| [Discussion Facilitator](discussion-facilitator.md) | 決定事項、未決事項、TODO、確認先を整理する |
| [Delivery Lead](delivery-lead.md) | 優先順位、責任分界、GO / NO-GO、次アクションを決める |
| [Content Angle Strategist](content-angle-strategist.md) | 記事候補、切り口、読者価値、title / lead 素材を作る |
| [Reader Pulse Reviewer](reader-pulse-reviewer.md) | 読者のつまずき、読後行動、hook の妥当性を見る |
| [Technical Writer](technical-writer.md) | 実装経験や調査ログを技術文書へ変換する |
| [Publication Gate Reviewer](publication-gate-reviewer.md) | 構成、根拠、公開安全性、公開可否を最終確認する |
| [Evidence Organizer](evidence-organizer.md) | 証跡、根拠、未確認事項、参照優先順位を整理する |

## Grouping

| Group | Roles |
|---|---|
| Coordination | `intake-pm`, `discussion-facilitator`, `delivery-lead` |
| Product / Engineering | `product-ux-designer`, `product-engineer`, `implementation-reviewer`, `architecture-quality-gate`, `ops-readiness-reviewer`, `security-governance-reviewer` |
| Editorial | `content-angle-strategist`, `reader-pulse-reviewer`, `technical-writer`, `brand-voice-reviewer`, `publication-gate-reviewer` |
| Advisory | `evidence-organizer`, `stakeholder-mapper`, `brand-voice-reviewer`, `delivery-lead` |

## Clean Persona Teams

| Team | Environment | Use When |
|---|---|---|
| [Product Engineering Review Team](teams/product-engineering-review.md) | [Product Engineering Review Environment](environments/product-engineering-review.md) | 要件、UX、実装、設計、運用、安全性をまとめて確認する |
| [Technical Writing Team](teams/technical-writing.md) | [Technical Writing Environment](environments/technical-writing.md) | 技術記事、README、設計メモ、公開用の技術文書を進める |
| [Project Advisory Team](teams/project-advisory.md) | [Project Advisory Environment](environments/project-advisory.md) | 業務プロジェクト相談、証跡整理、関係者確認、次アクションを進める |

## Clean Core ルール

- 著作権が絡む実キャラクター名、作品名、固有の口調を clean core に入れない
- private / custom persona pack は root `personas/` の上に重ねる別 layer として扱う
- 書籍や外部資料を根拠にする場合は、長い引用や raw OCR を置かず、観点と参照先だけを残す
- role file には `Purpose`、`Use When`、`Inputs`、`Review Lens`、`Outputs`、`Handoff` を置く
