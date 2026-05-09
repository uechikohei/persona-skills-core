---
name: stakeholder-alignment
description: 確認先、確認順、合意形成、期待値調整、説明方針を focused advisory として整理したいときに使う。
---

# Stakeholder Alignment Skill

This skill is a focused runtime entrypoint for stakeholder alignment.

## Start Here

1. 実行手順として `../../workflows/advisory/stakeholder-alignment.md` を読む
2. 主担当 role として `../../personas/stakeholder-mapper.md` を読む
3. 文面調整が必要なら `../../personas/brand-voice-reviewer.md` を読む
4. private source や meeting note を扱う場合は `../../tools/source-policy/README.md` を読む

## Preconditions

- decision memo、risk note、ticket、meeting note、または相談内容がある
- 影響範囲、期限、確認したい相手または role が分かる

## Stop Conditions

- 目的、期限、影響範囲が不明なら `project-advisory` の Hearing へ戻す
- 外部送信、Slack / Backlog / email 投稿は human approval を待つ
- company name、person name、private URL を含む出力は source policy に従って mask する
