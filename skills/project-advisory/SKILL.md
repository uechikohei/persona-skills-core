---
name: project-advisory
description: 業務プロジェクトの進め方、証跡整理、関係者確認、リスク、次アクションをペルソナ駆動の相談ワークフローで相談したいときに使う。
---

# プロジェクト相談 スキル

このスキルは、プロジェクト相談を開始するための薄い実行入口です。

## 開始手順

1. 実行手順として `../../workflows/advisory/project-advisory.md` を読む
2. チームと進行ルールとして `../../personas/teams/project-advisory.md` と `../../personas/environments/project-advisory.md` を読む
3. 担当役割は `../../personas/README.md` から必要なものだけ読む
4. Custom Packが提供する証跡や local source が必要なら、その Custom Pack のソース参照ルーティングを読む

## ルーティング

- 状況整理から始める場合: `intake-pm`
- 証跡整理が主目的の場合: `evidence-organizer`
- 確認先や合意形成が主目的の場合: `stakeholder-mapper`
- Slack / Backlog / proposal 文面が主目的の場合: `brand-voice-reviewer`
- 優先順位や GO / NO-GO が主目的の場合: `delivery-lead`

## 出力契約

- 判断、確認先、根拠、次アクションを分ける
- private source、顧客名、account ID、raw log は出力しない
- 外部送信や 利用者向け system の変更は人間承認を待つ
