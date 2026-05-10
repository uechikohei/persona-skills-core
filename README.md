# Persona Skills Core

Codex / Claude Code から共通利用する、公開用の persona-driven skill library です。

Repository: https://github.com/uechikohei/persona-skills-core

この repository は、[agent-config-core](https://github.com/uechikohei/agent-config-core) で配信する global instruction の任意拡張として使えます。プロジェクトごとに skill や workflow を重複登録せず、共通の skill entry point、workflow、仮想担当者をまとめて参照できるようにします。

`agent-config-core` を使わず、この repository の Bootstrap CLI だけで Codex / Claude Code に直接登録することもできます。

## Quick Start

```bash
git clone https://github.com/uechikohei/persona-skills-core.git
cd persona-skills-core
python3 scripts/persona-skills.py install-codex-plugin --apply
python3 scripts/persona-skills.py install-claude-skills --apply
```

Codex は新規セッションで `$` を押し、`persona-skills:technical-writing` などが候補に出ることを確認します。

Claude Code は新規セッションで `/` を押し、`/technical-writing` などが候補に出ることを確認します。

## Concepts

- `Skill`: Codex / Claude Code から見える入口
- `Workflow`: 確認順、担当 persona、成果物、停止条件をまとめた運用手順
- `Persona`: 作業に必要な役割と判断観点を持つ仮想担当者
- `Tool`: workflow から再利用する policy、checklist、script、template
- `Custom Pack`: 個人や組織ごとの persona、environment、source routing を重ねる拡張

```text
ユーザー依頼
  -> skills/<skill>/SKILL.md
  -> workflows/<workflow>.md
  -> personas/ と tools/
  -> 成果物
```

## Bootstrap CLI

global instruction に参照 block を足すだけなら、agent がこの repository を辿れるようになります。ただし、Codex の `$` skill mention や Claude Code の `/` slash skill 候補として出すには、plugin / skill directory の登録が必要です。

```bash
python3 scripts/persona-skills.py status
python3 scripts/persona-skills.py install --dry-run
python3 scripts/persona-skills.py install --apply
```

<details>
<summary>Codex setup</summary>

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
<summary>Claude Code setup</summary>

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
<summary>Skill / persona list</summary>

主な skill:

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

主な team:

- [Product Engineering Review Team](personas/teams/product-engineering-review.md)
- [Technical Writing Team](personas/teams/technical-writing.md)
- [Project Advisory Team](personas/teams/project-advisory.md)

</details>

<details>
<summary>Repository layout</summary>

```text
skills/
workflows/
personas/
tools/
scripts/
tests/
```

</details>

## License

MIT License.

Copyright (c) 2026 Kohei Uechi.

See [LICENSE](LICENSE).
