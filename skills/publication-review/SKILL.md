---
name: publication-review
description: 公開前の技術文書、記事、README、proposal を、根拠、技術妥当性、文体、公開安全性の gate で確認するときに使う。
---

# Publication Review Skill

This skill is a focused runtime entrypoint for publication gates.

## Start Here

1. 実行手順として `../../workflows/editorial/publication-review.md` を読む
2. 公開安全性の境界として `../../tools/source-policy/README.md` を読む
3. 詳細 checklist が必要なら `../../tools/publication-review/README.md` を読む
4. 担当 role は `../../personas/publication-gate-reviewer.md` を中心に、必要なものだけ読む
5. custom pack が提供する書籍、既存記事 inventory、session log が必要なら、その custom pack の source routing を読む

## Preconditions

- review 対象の draft、または draft path がある
- draft の目的、読者、公開先が分かる
- 主要な根拠、検証結果、未確認事項が分かる

## Stop Conditions

- draft がない場合は `technical-writing` の Intake / Structure へ戻す
- public safety、契約、個人情報、secret、顧客情報に不明点がある場合は `human_required` にする
- repo write、push、publish は human approval を待つ
