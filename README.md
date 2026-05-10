# Persona Skills

Persona Skills Core は、Codex / Claude Code から共通利用する clean skill library です。

プロジェクトごとに skill や workflow を重複登録せず、グローバルな agent 設定からこの repository を参照できるようにします。agent は `skills/` の入口を読み、対応する `workflows/`、`personas/`、`tools/` を辿って作業します。

## Status

初期設計中です。

この repository は clean core です。著作権が絡むキャラクター由来 persona、個人ローカル path、raw log、private source、PDF 本文は入れません。個人用 persona や環境設定は custom pack として別 repository で重ねます。

## Concepts

| 概念 | 役割 |
|---|---|
| Skill | Codex / Claude Code から見える入口。ユーザー依頼をどの workflow に渡すかを決める |
| Workflow | skill を実行する運用手順書。確認順、担当 persona、成果物、停止条件を定義する |
| Persona | 作業に必要な役割と判断観点を持つ仮想担当者 |
| Tool | 複数 workflow で再利用する policy、checklist、script、template |
| Custom Pack | 個人用 persona、environment、source routing を clean core に重ねる拡張 |

## Flow

```text
ユーザー依頼
  -> skills/<skill>/SKILL.md
  -> workflows/<workflow>.md
  -> personas/ と tools/
  -> 成果物
```

`skills/` は runtime adapter です。実際の進行手順は `workflows/` に置きます。

## Repository Layout

```text
skills/
  technical-writing/
  product-engineering-review/
  project-advisory/
workflows/
personas/
tools/
scripts/
tests/
```

## Core Skills

| Skill | 対応する作業 |
|---|---|
| [technical-writing](skills/technical-writing/SKILL.md) | 技術記事、README、設計メモ、公開用の技術文書 |
| [product-engineering-review](skills/product-engineering-review/SKILL.md) | 要件、UX、実装、設計、運用、安全性 review |
| [project-advisory](skills/project-advisory/SKILL.md) | 業務プロジェクト相談、証跡整理、確認先、次アクション |

## Focused Skills

Core skill の途中から安全に開始できる場合だけ使う直行入口です。

| Skill | 対応する作業 |
|---|---|
| [publication-review](skills/publication-review/SKILL.md) | draft がある状態から公開前 gate を行う |
| [content-angle-research](skills/content-angle-research/SKILL.md) | 記事候補、切り口、読者価値、title / lead 素材を整理する |
| [article-drafting](skills/article-drafting/SKILL.md) | 選定済みテーマから paragraph memo、outline、draft を作る |
| [implementation-review](skills/implementation-review/SKILL.md) | diff や code path がある状態から実装レビューを行う |
| [architecture-review](skills/architecture-review/SKILL.md) | design note や ADR がある状態から設計レビューを行う |
| [security-governance-review](skills/security-governance-review/SKILL.md) | secret、権限、公開安全性、AI 利用を確認する |
| [ops-readiness-review](skills/ops-readiness-review/SKILL.md) | リリース、監視、ログ、Runbook、rollback を確認する |
| [stakeholder-alignment](skills/stakeholder-alignment/SKILL.md) | 確認先、確認順、合意形成、説明方針を整理する |
| [meeting-action-review](skills/meeting-action-review/SKILL.md) | meeting note から決定事項、未決事項、TODO を整理する |

## Initial Personas

初期版では、著作権リスクのない汎用 persona / role lens と clean 用の架空 team / environment を [personas/](personas/README.md) に置いています。

| Team | Use When |
|---|---|
| [Product Engineering Review Team](personas/teams/product-engineering-review.md) | 要件、UX、実装、設計、運用、安全性をまとめて確認する |
| [Technical Writing Team](personas/teams/technical-writing.md) | 技術記事、README、設計メモ、公開用の技術文書を進める |
| [Project Advisory Team](personas/teams/project-advisory.md) | 業務プロジェクト相談、証跡整理、関係者確認、次アクションを進める |

## Bootstrap CLI

CLI は2種類の設定を扱います。

- `~/.codex/AGENTS.md` と `~/.claude/CLAUDE.md` に Persona Skills の参照 block を入れる
- Codex plugin として使うため、local plugin / marketplace / config を設定する
- 互換確認用に、`skills/` 配下の各 skill を `~/.codex/skills/` へ symlink する
- Claude Code の slash skill として使うため、`skills/` 配下の各 skill を `~/.claude/skills/` へ symlink する

書き込み操作は default dry-run です。実行時は `--apply` を明示します。

```bash
python3 scripts/persona-skills.py status
python3 scripts/persona-skills.py install --dry-run
python3 scripts/persona-skills.py install --apply
python3 scripts/persona-skills.py uninstall --dry-run
```

Codex plugin として登録する場合は、repo root を local plugin として symlink し、personal marketplace と `~/.codex/config.toml` に登録します。

```bash
python3 scripts/persona-skills.py codex-plugin-status
python3 scripts/persona-skills.py install-codex-plugin --dry-run
python3 scripts/persona-skills.py install-codex-plugin --apply
python3 scripts/persona-skills.py uninstall-codex-plugin --dry-run
```

Codex での通常セットアップは次です。

```bash
python3 scripts/persona-skills.py install-codex-plugin --apply
python3 scripts/persona-skills.py codex-plugin-status
```

期待値:

- `manifest: present`
- `plugin symlink: linked`
- `plugin cache symlink: linked`
- `marketplace entry: present`
- `config marketplace: present`
- `config plugin: enabled`

Codex の `/` は slash command 一覧であり、Persona Skills の一覧確認には使いません。Codex で明示呼び出し UX を確認する場合は、plugin 登録後に Codex を再起動し、入力欄で `$` を押して skill mention 候補を開きます。

```text
$
```

期待値:

- `persona-skills:technical-writing` などの Persona Skills が候補に出る
- 選択後、対象 skill の `SKILL.md` が読まれる

Codex skill directory への symlink 登録状態は次で確認します。これは skill discovery の互換確認用です。

```bash
python3 scripts/persona-skills.py codex-skills-status
python3 scripts/persona-skills.py install-codex-skills --dry-run
python3 scripts/persona-skills.py install-codex-skills --apply
python3 scripts/persona-skills.py uninstall-codex-skills --dry-run
```

Claude Code で `/skill-name` として呼び出す場合は、native skill directory へ symlink 登録します。

```bash
python3 scripts/persona-skills.py claude-skills-status
python3 scripts/persona-skills.py install-claude-skills --dry-run
python3 scripts/persona-skills.py install-claude-skills --apply
python3 scripts/persona-skills.py uninstall-claude-skills --dry-run
```

Claude Code での通常セットアップは次です。

```bash
python3 scripts/persona-skills.py install-claude-skills --apply
python3 scripts/persona-skills.py claude-skills-status
```

期待値:

- `technical-writing: linked`
- 他の Persona Skills も `linked`
- `conflict` が出ない

Claude Code では、登録後に Claude Code を再起動し、入力欄で `/` を押して slash skill 候補を開きます。

```text
/
```

期待値:

- `/technical-writing` が候補に出る
- `/product-engineering-review` など他の Persona Skills も候補に出る

最小動作確認プロンプト:

```text
technical-writing を使って、READMEレビューの進め方を提案してください。
参照した Persona Skills のローカルpathも2件以上書いてください。
```

検証では `--codex-path` と `--claude-path` で一時 fixture file を指定します。
Codex plugin / skill symlink、Claude Code skill symlink の検証では `--home`、`--codex-plugin-path`、`--codex-plugin-cache-path`、`--codex-skills-path`、`--claude-skills-path` で一時 directory を指定します。

## Design Rules

- skill は workflow へ routing する薄い入口にする
- workflow に実行順、担当 persona、成果物、停止条件を書く
- persona 本文は skill ごとに重複させない
- team は persona の組み合わせ、environment は進行状態・会話契約・停止条件を定義する
- local path、raw log、secret、PDF 本文は skill / workflow に書かない
- 著作権が絡む実キャラクター由来 persona は clean core に入れない
- custom persona、environment、PDF / local source routing は custom pack 側に置く
