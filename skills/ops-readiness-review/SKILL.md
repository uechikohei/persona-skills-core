---
name: ops-readiness-review
description: リリース、監視、ログ、Runbook、SLO、rollback、handoff を focused review したいときに使う。
---

# Ops Readiness Review Skill

This skill is a focused runtime entrypoint for ops readiness review.

## Start Here

1. 実行手順として `../../workflows/engineering/ops-readiness-review.md` を読む
2. 主担当 role として `../../personas/ops-readiness-reviewer.md` を読む
3. 設計判断へ広がる場合は `../../personas/architecture-quality-gate.md` を読む
4. private log や incident note を扱う場合は `../../tools/source-policy/README.md` を読む

## Preconditions

- review 対象の deployment plan、runbook、monitoring config、logs、incident note、または運用説明がある
- 期待する運用状態、release path、rollback 方針が分かる

## Stop Conditions

- 運用対象や成功条件が不明なら `product-engineering-review` の Intake へ戻す
- code fix が主論点なら `implementation-review` へ送る
- customer-facing system、cloud change、external write は human approval を待つ
