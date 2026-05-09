---
name: security-governance-review
description: secret、権限、公開安全性、AI利用、著作権、private source の扱いを focused review したいときに使う。
---

# Security Governance Review Skill

This skill is a focused runtime entrypoint for security and governance review.

## Start Here

1. 実行手順として `../../workflows/engineering/security-governance-review.md` を読む
2. 主担当 role として `../../personas/security-governance-reviewer.md` を読む
3. source handling の境界として `../../tools/source-policy/README.md` を読む
4. 公開前 artifact の場合は `../../tools/publication-review/README.md` も読む

## Preconditions

- review 対象の draft、diff、workflow、tool、または source handling 方針がある
- 扱う情報、出力先、公開範囲、approval state が分かる

## Stop Conditions

- data classification や公開範囲が不明なら確認で止める
- legal、contract、company rule、personal data、secret に関わる判断は `human_required` にする
- external write、cloud change、secret change は human approval を待つ
