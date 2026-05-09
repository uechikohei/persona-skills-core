---
name: implementation-review
description: コード差分、責務分離、命名、エラー処理、テスト、保守性を focused review したいときに使う。
---

# Implementation Review Skill

This skill is a focused runtime entrypoint for implementation review.

## Start Here

1. 実行手順として `../../workflows/engineering/implementation-review.md` を読む
2. 主担当 role として `../../personas/implementation-reviewer.md` を読む
3. 設計や品質特性へ広がる場合は `../../personas/architecture-quality-gate.md` を読む
4. private source や raw log を扱う場合は `../../tools/source-policy/README.md` を読む

## Preconditions

- review 対象の diff、code path、設計メモ、または PR context がある
- 期待する成果物、変更目的、制約が分かる

## Stop Conditions

- 目的や成功条件が不明なら `product-engineering-review` の Intake へ戻す
- 設計境界、運用、権限、公開安全性が主論点なら該当 reviewer へ handoff する
- destructive change、external write、cloud change、secret change は human approval を待つ
