# Architecture Review Workflow

## Purpose

設計判断、component 境界、品質特性、コスト、長期負債、ADR 候補を focused review として確認する。

## Inputs

- design doc、ADR、repository layout、workflow、移行案
- 制約、品質特性、運用要件、公開範囲
- 関連する Git diff、issue、handoff

## Preconditions

設計として何を判断したいか不明な場合は開始しない。要件整理から必要な場合は [product-engineering-review](product-engineering-review.md) へ戻す。

## Steps

| Step | Role | Inputs | Outputs | Stop / Gate |
|---|---|---|---|---|
| Decision Frame | [Intake PM](../../personas/intake-pm.md) | request, design context | decision question, constraints | 判断対象と制約が不明なら確認する |
| Evidence | [Evidence Organizer](../../personas/evidence-organizer.md) | docs, repo, ADR, diff | `Evidence Map` | 根拠不足なら `[未検証]` を明記する |
| Boundary Review | [Architecture Quality Gate](../../personas/architecture-quality-gate.md) | layout, components, responsibilities | boundary findings | runtime / reference / tool / workflow の混在を指摘する |
| Tradeoff Review | [Architecture Quality Gate](../../personas/architecture-quality-gate.md) | constraints, quality attributes | `Tradeoff Note` | 採用理由と捨てるものが曖昧なら rework |
| Implementation Impact | [Implementation Reviewer](../../personas/implementation-reviewer.md) | tradeoff, code paths | implementation risks | 実装変更が必要なら next slice を出す |
| Ops Impact | [Ops Readiness Reviewer](../../personas/ops-readiness-reviewer.md) | release path, observability | ops risks | 調査性や rollback がないなら release 前に止める |
| ADR Decision | [Delivery Lead](../../personas/delivery-lead.md) | findings, tradeoff | ADR candidate, next action | 判断が大きい場合は ADR に残す |

## Output Contract

- 採用案、却下案、保留案を分ける
- tradeoff、品質特性、影響範囲、migration cost を明示する
- ADR が必要な場合は、context、decision、consequence を短く出す
- `[事実]` `[推測]` `[未検証]` を使い分ける

## Human Approval Gates

- 仕様や責任分界を変える判断
- public / private 境界、security-sensitive change
- 修正範囲が当初依頼を超える場合

## References

- Parent workflow: [product-engineering-review.md](product-engineering-review.md)
- Source policy: [tools/source-policy](../../tools/source-policy/README.md)
- Public roles: [personas](../../personas/README.md)
