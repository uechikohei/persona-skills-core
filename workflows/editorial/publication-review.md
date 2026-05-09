# Publication Review Workflow

## Purpose

公開前の技術文書、記事、README、proposal を、根拠、技術妥当性、文体、公開安全性の gate で確認する。

## Inputs

- review 対象の draft、または draft path
- 読者、公開先、公開範囲、媒体ルール
- 検証結果、source references、未確認事項
- brand / voice guide がある場合はその参照先

## Preconditions

draft がない場合は開始しない。候補化や構成から必要な場合は [technical-writing](technical-writing.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Intake | [Intake PM](../../personas/intake-pm.md) | request, draft, target publication | review scope, open questions | 公開先、読者、draft 状態が不明なら確認で止める |
| Evidence Check | [Evidence Organizer](../../personas/evidence-organizer.md) | draft, references, validation notes | `Evidence Map` | 根拠不足、raw log 混入、未検証断定があれば rework |
| Editorial Gate | [Technical Writer](../../personas/technical-writer.md), [Brand Voice Reviewer](../../personas/brand-voice-reviewer.md) | draft, reader, brand guide | editorial findings | title / lead の約束を本文で回収できない場合は rework |
| Technical Gate | [Implementation Reviewer](../../personas/implementation-reviewer.md), [Ops Readiness Reviewer](../../personas/ops-readiness-reviewer.md) | draft, code, commands, current facts | technical findings | 技術主張、手順、前提条件に重大な不備があれば rework |
| Safety Gate | [Security Governance Reviewer](../../personas/security-governance-reviewer.md) | draft, source policy, publication scope | safety findings | secret、private source、個人情報、契約リスクがあれば `human_required` |
| Decision | [Publication Gate Reviewer](../../personas/publication-gate-reviewer.md), [Delivery Lead](../../personas/delivery-lead.md) | all findings | `Publication Review Record` | decision が `rework` / `human_required` なら公開しない |

## Output Contract

- 最終出力は `Publication Review Record` にする
- decision は `ok` / `conditional` / `rework` / `human_required` のいずれかにする
- 修正必須、任意改善、確認待ちを分ける
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- public repository への write、push、publish
- `conditional` または `human_required` の公開判断
- legal、contract、company rule、personal data、secret に関わる判断

## References

- Parent workflow: [technical-writing.md](technical-writing.md)
- Review checklist: [tools/publication-review](../../tools/publication-review/README.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
