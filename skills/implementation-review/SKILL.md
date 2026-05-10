---
name: implementation-review
description: コード差分、責務分離、命名、エラー処理、テスト、保守性を 焦点を絞ってレビューしたいときに使う。
---

# 実装レビュー スキル

このスキルは、実装レビューを開始するための絞り込んだ実行入口です。

## 開始手順

1. 実行手順として `../../workflows/engineering/implementation-review.md` を読む
2. 主担当役割 として `../../personas/implementation-reviewer.md` を読む
3. 設計や品質特性へ広がる場合は `../../personas/architecture-quality-gate.md` を読む
4. private source や raw log を扱う場合は `../../tools/source-policy/README.md` を読む

## 前提条件

- レビュー対象のdiff、コード path、設計メモ、または PR context がある
- 期待する成果物、変更目的、制約が分かる

## 停止条件

- 目的や成功条件が不明なら `product-engineering-review` の Intake へ戻す
- 設計境界、運用、権限、公開安全性が主論点なら該当レビュアー へ 引き継ぎする
- 破壊的変更、外部書き込み、cloud変更、secret変更 は人間承認を待つ
