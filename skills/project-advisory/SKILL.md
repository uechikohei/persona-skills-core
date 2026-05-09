---
name: project-advisory
description: 業務プロジェクトの進め方、証跡整理、関係者確認、リスク、次アクションを persona-driven advisory workflow で相談したいときに使う。
---

# Project Advisory Skill

This skill is a thin runtime entrypoint for project advisory work.

## Start Here

1. 実行手順として `../../workflows/advisory/project-advisory.md` を読む
2. team と進行ルールとして `../../personas/teams/project-advisory.md` と `../../personas/environments/project-advisory.md` を読む
3. 担当 role は `../../personas/README.md` から必要なものだけ読む
4. custom pack が提供する証跡や local source が必要なら、その custom pack の source routing を読む

## Routing

- 状況整理から始める場合: `intake-pm`
- 証跡整理が主目的の場合: `evidence-organizer`
- 確認先や合意形成が主目的の場合: `stakeholder-mapper`
- Slack / Backlog / proposal 文面が主目的の場合: `brand-voice-reviewer`
- 優先順位や GO / NO-GO が主目的の場合: `delivery-lead`

## Output Contract

- 判断、確認先、根拠、次アクションを分ける
- private source、顧客名、account ID、raw log は出力しない
- 外部送信や customer-facing system の変更は human approval を待つ
