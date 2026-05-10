---
name: architecture-review
description: 設計判断、コンポーネント境界、品質特性、コスト、長期負債、ADR 候補を焦点を絞ってレビューしたいときに使う。
---

# 設計レビュー スキル

このスキルは、設計レビューを開始するための絞り込んだ実行入口です。

## 開始手順

1. 実行手順として `../../workflows/engineering/architecture-review.md` を読む
2. 主担当役割 として `../../personas/architecture-quality-gate.md` を読む
3. 実装詳細へ落ちる場合は `../../personas/implementation-reviewer.md` を読む
4. 運用影響がある場合は `../../personas/ops-readiness-reviewer.md` を読む
5. private source や raw log を扱う場合は `../../tools/source-policy/README.md` を読む

## 前提条件

- レビュー対象の 設計メモ、ADR、repository layout、workflow、または移行案がある
- 優先したい品質特性、制約、変更目的が分かる

## 停止条件

- 目的や成功条件が不明なら `product-engineering-review` の Intake へ戻す
- 実装差分だけを見る依頼なら `implementation-review` へ送る
- secret、公開安全性、権限が主論点なら `security-governance-reviewer` へ 引き継ぎする
