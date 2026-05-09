---
name: meeting-action-review
description: meeting note、review thread、handoff から決定事項、未決事項、TODO、確認先を整理したいときに使う。
---

# Meeting Action Review Skill

This skill is a focused runtime entrypoint for meeting and action review.

## Start Here

1. 実行手順として `../../workflows/advisory/meeting-action-review.md` を読む
2. 主担当 role として `../../personas/discussion-facilitator.md` を読む
3. 確認先整理が必要なら `../../personas/stakeholder-mapper.md` を読む
4. private meeting note や raw log を扱う場合は `../../tools/source-policy/README.md` を読む

## Preconditions

- meeting note、review thread、handoff、または複数 reviewer のコメントがある
- 何を次回に引き継ぎたいか、または何を決めたいかが分かる

## Stop Conditions

- 目的や対象 meeting が不明なら `project-advisory` の Hearing へ戻す
- raw transcript をそのまま転載しない
- 外部送信、Slack / Backlog / email 投稿は human approval を待つ
