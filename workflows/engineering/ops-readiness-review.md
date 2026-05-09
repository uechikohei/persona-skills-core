# Ops Readiness Review Workflow

## Purpose

リリース、監視、ログ、Runbook、SLO、rollback、handoff を focused review として確認する。

## Inputs

- deployment plan、runbook、monitoring config、logs、incident note
- Git diff、CI output、release note、handoff
- 運用者、確認先、rollback path、post-release check

## Preconditions

運用対象や release path が不明な場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Scope | [Intake PM](../../personas/intake-pm.md) | request, release context | ops review scope | 対象 system と release path が不明なら確認する |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | runbook, logs, CI, configs | `Evidence Map` | private log は source policy に従って扱う |
| Observability | [Ops Readiness Reviewer](../../personas/ops-readiness-reviewer.md) | logs, metrics, alerts | o11y findings | alert が行動不能なら rework |
| Runbook | [Ops Readiness Reviewer](../../personas/ops-readiness-reviewer.md) | runbook, failure modes | `Runbook TODO` | rollback、retry、escalation がないなら release 前に止める |
| Release Risk | [Architecture Quality Gate](../../personas/architecture-quality-gate.md) | findings, constraints | release risks | 設計判断が必要なら ADR 候補へ送る |
| Handoff | [Stakeholder Mapper](../../personas/stakeholder-mapper.md), [Delivery Lead](../../personas/delivery-lead.md) | findings, owners | confirmation path, next action | customer-facing impact がある場合は human approval |

## Output Contract

- `Ops Readiness Note` を出す
- 監視、ログ、Runbook、rollback、post-release check を分ける
- 誰が何を見て、いつ判断するかを明示する
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- cloud change、customer-facing system、external write
- rollback / release の実行
- incident や private log の転記

## References

- Parent workflow: [product-engineering-review.md](product-engineering-review.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
