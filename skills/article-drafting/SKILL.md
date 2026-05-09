---
name: article-drafting
description: 選定済みの技術記事テーマ、根拠、読者像から paragraph memo、outline、draft を作るときに使う。
---

# Article Drafting Skill

This skill is a focused runtime entrypoint for drafting technical articles.

## Start Here

1. 実行手順として `../../workflows/editorial/article-drafting.md` を読む
2. 主担当 role として `../../personas/technical-writer.md` を読む
3. 読者前提を見る場合は `../../personas/reader-pulse-reviewer.md` を読む
4. 公開安全性の境界として `../../tools/source-policy/README.md` を読む

## Preconditions

- 採用済みのテーマ、読者、記事の目的がある
- draft の根拠になる note、diff、検証結果、references がある
- 未確認事項を draft 内で断定しない方針がある

## Stop Conditions

- テーマや読者が未選定なら `technical-writing` の Intake / Angle へ戻す
- 根拠不足なら Evidence step へ戻し、draft を進めない
- repo write、push、publish は human approval を待つ
