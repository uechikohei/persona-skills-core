---
name: security-governance-review
description: secret、権限、公開安全性、AI利用、著作権、private source の扱いを 焦点を絞ってレビューしたいときに使う。
---

# セキュリティ / ガバナンスレビュー スキル

このスキルは、セキュリティとガバナンスのレビューを開始するための絞り込んだ実行入口です。

## 開始手順

1. 実行手順として `../../workflows/engineering/security-governance-review.md` を読む
2. 主担当役割 として `../../personas/security-governance-reviewer.md` を読む
3. source handling の境界として `../../tools/source-policy/README.md` を読む
4. 公開前artifact の場合は `../../tools/publication-review/README.md` も読む

## 前提条件

- レビュー対象の草稿、diff、workflow、tool、または source handling 方針がある
- 扱う情報、出力先、公開範囲、承認状態 が分かる

## 停止条件

- データ分類 や公開範囲が不明なら確認で止める
- legal、contract、company rule、personal data、secret に関わる判断は `human_required` にする
- 外部書き込み、cloud変更、secret変更 は人間承認を待つ
