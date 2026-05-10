# Persona Skills Core

Codex / Claude Code から共通利用する、公開用のペルソナ駆動スキルライブラリです。

リポジトリ: https://github.com/uechikohei/persona-skills-core

このリポジトリは、[agent-config-core](https://github.com/uechikohei/agent-config-core) で配信するグローバル指示の任意拡張として使えます。プロジェクトごとにスキルやワークフローを重複登録せず、共通のスキル入口、ワークフロー、仮想担当者をまとめて参照できるようにします。

`agent-config-core` を使わず、このリポジトリの Bootstrap CLI だけで Codex / Claude Code に直接登録することもできます。

## クイックスタート

```bash
git clone https://github.com/uechikohei/persona-skills-core.git
cd persona-skills-core
python3 scripts/persona-skills.py install-codex-plugin --apply
python3 scripts/persona-skills.py install-claude-skills --apply
```

Codex は新規セッションで `$` を押し、`persona-skills:technical-writing` などが候補に出ることを確認します。

Claude Code は新規セッションで `/` を押し、`/technical-writing` などが候補に出ることを確認します。

## 概念

- `Skill`: Codex / Claude Code から見える入口
- `Workflow`: 確認順、担当ペルソナ、成果物、停止条件をまとめた運用手順
- `Persona`: 作業に必要な役割と判断観点を持つ仮想担当者
- `Tool`: ワークフローから再利用するポリシー、チェックリスト、スクリプト、テンプレート
- `Custom Pack`: 個人や組織ごとのペルソナ、進行環境、ソース参照ルーティングを重ねる拡張

```text
ユーザー依頼
  -> skills/<skill>/SKILL.md
  -> workflows/<workflow>.md
  -> personas/ と tools/
  -> 成果物
```

## Bootstrap CLI

グローバル指示に参照ブロックを足すだけなら、agent がこのリポジトリを辿れるようになります。ただし、Codex の `$` skill mention や Claude Code の `/` スラッシュスキル候補として出すには、plugin / skill directory への登録が必要です。

```bash
python3 scripts/persona-skills.py status
python3 scripts/persona-skills.py install --dry-run
python3 scripts/persona-skills.py install --apply
```

<details>
<summary>Codex の設定</summary>

```bash
python3 scripts/persona-skills.py codex-plugin-status
python3 scripts/persona-skills.py install-codex-plugin --dry-run
python3 scripts/persona-skills.py install-codex-plugin --apply
```

期待値:

- `manifest: present`
- `plugin symlink: linked`
- `plugin cache symlink: linked`
- `marketplace entry: present`
- `config marketplace: present`
- `config plugin: enabled`

互換確認用に `~/.codex/skills/` へ symlink する場合:

```bash
python3 scripts/persona-skills.py codex-skills-status
python3 scripts/persona-skills.py install-codex-skills --apply
```

</details>

<details>
<summary>Claude Code の設定</summary>

```bash
python3 scripts/persona-skills.py claude-skills-status
python3 scripts/persona-skills.py install-claude-skills --dry-run
python3 scripts/persona-skills.py install-claude-skills --apply
```

期待値:

- `technical-writing: linked`
- 他の Persona Skills も `linked`
- `conflict` が出ない

</details>

<details>
<summary>スキルと仮想担当者の一覧</summary>

主なスキル:

- [technical-writing](skills/technical-writing/SKILL.md)
- [product-engineering-review](skills/product-engineering-review/SKILL.md)
- [project-advisory](skills/project-advisory/SKILL.md)
- [publication-review](skills/publication-review/SKILL.md)
- [implementation-review](skills/implementation-review/SKILL.md)
- [architecture-review](skills/architecture-review/SKILL.md)
- [security-governance-review](skills/security-governance-review/SKILL.md)
- [ops-readiness-review](skills/ops-readiness-review/SKILL.md)
- [stakeholder-alignment](skills/stakeholder-alignment/SKILL.md)
- [meeting-action-review](skills/meeting-action-review/SKILL.md)

主なチーム:

- [プロダクトエンジニアリングレビューチーム](personas/teams/product-engineering-review.md)
- [技術文書作成チーム](personas/teams/technical-writing.md)
- [プロジェクト相談チーム](personas/teams/project-advisory.md)

</details>

<details>
<summary>ディレクトリ構成</summary>

```text
skills/
workflows/
personas/
tools/
scripts/
tests/
```

</details>

## ライセンス

MIT License.

Copyright (c) 2026 Kohei Uechi.

詳細は [LICENSE](LICENSE) を参照してください。
