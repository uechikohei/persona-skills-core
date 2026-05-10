---
name: ops-readiness-review
description: リリース、監視、ログ、Runbook、SLO、rollback、引き継ぎを焦点を絞ってレビューしたいときに使う。
---

# 運用準備レビュー スキル

このスキルは、運用準備レビューを開始するための絞り込んだ実行入口です。

## 開始手順

1. 実行手順として `../../workflows/engineering/ops-readiness-review.md` を読む
2. 主担当役割 として `../../personas/ops-readiness-reviewer.md` を読む
3. 設計判断へ広がる場合は `../../personas/architecture-quality-gate.md` を読む
4. private log や incident note を扱う場合は `../../tools/source-policy/README.md` を読む

## 前提条件

- レビュー対象の deployment plan、runbook、monitoring config、log、incident note、または運用説明がある
- 期待する運用状態、リリース経路、rollback 方針が分かる

## 停止条件

- 運用対象や成功条件が不明なら `product-engineering-review` の Intake へ戻す
- コード fix が主論点なら `implementation-review` へ送る
- 利用者向け system、cloud変更、外部書き込み は人間承認を待つ
