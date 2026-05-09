# Implementation Review Workflow

## Purpose

コード差分、責務分離、命名、エラー処理、テスト、保守性を focused review として確認する。

## Inputs

- Git diff、code path、PR、issue、design note
- テスト結果、CI output、再現手順
- 変更目的、制約、受け入れ条件

## Preconditions

目的や成功条件が分からない場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Scope | [Product Engineer](../../personas/product-engineer.md) | request, diff, issue | review scope, assumptions | 何を守る変更か不明なら確認する |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | diff, tests, CI, docs | `Evidence Map` | diff や実行結果が不足する場合は `[未検証]` を明記する |
| Code Review | [Implementation Reviewer](../../personas/implementation-reviewer.md) | code, tests, evidence | findings, required fixes | bug、missing test、責務混在を findings の先頭に出す |
| Boundary Check | [Architecture Quality Gate](../../personas/architecture-quality-gate.md) | findings, module boundaries | boundary risks, ADR candidates | 変更が設計判断に及ぶなら ADR 候補へ送る |
| Validation Plan | [Implementation Reviewer](../../personas/implementation-reviewer.md) | findings, risk | test plan, commands | 追加検証なしに断定しない |
| Handoff | [Delivery Lead](../../personas/delivery-lead.md) | findings, validation | next action, owner, priority | destructive / external write は human approval |

## Output Contract

- findings を severity 順に出す
- bug、risk、missing test、open question を summary より先に置く
- file path、line、command、test name など確認可能な証跡を添える
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- destructive change、external write、cloud change、secret change
- 修正範囲が当初依頼を超える場合
- public release、security-sensitive change

## References

- Parent workflow: [product-engineering-review.md](product-engineering-review.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
