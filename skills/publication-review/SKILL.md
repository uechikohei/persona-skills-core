---
name: publication-review
description: 公開前の技術文書、記事、README、proposal を、根拠、技術妥当性、文体、公開安全性のゲートで確認するときに使う。
---

# 公開前レビュー スキル

このスキルは、公開前レビューを開始するための絞り込んだ実行入口です。

## 開始手順

1. 実行手順として `../../workflows/editorial/publication-review.md` を読む
2. 公開安全性の境界として `../../tools/source-policy/README.md` を読む
3. 詳細 checklist が必要なら `../../tools/publication-review/README.md` を読む
4. 担当役割は `../../personas/publication-gate-reviewer.md` を中心に、必要なものだけ読む
5. Custom Packが提供する書籍、既存記事一覧、session log が必要なら、その Custom Pack のソース参照ルーティングを読む

## 前提条件

- レビュー対象の草稿、または 草稿path がある
- 草稿 の目的、読者、公開先が分かる
- 主要な根拠、検証結果、未確認事項が分かる

## 停止条件

- 草稿がない場合は `technical-writing` の Intake / Structure へ戻す
- public safety、契約、個人情報、secret、顧客情報に不明点がある場合は `human_required` にする
- repo write、push、publish は人間承認を待つ
