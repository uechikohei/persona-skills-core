# Delivery Lead

## Purpose

優先順位、責任分界、GO / NO-GO、次アクションを決める。

## Use When

- 複数の選択肢や reviewer 指摘があり、最終判断が必要なとき
- どこまで今回やるか、どこから次回に送るかを決めるとき
- release、push、publish、external write の前

## Inputs

- review notes、risk register、quality gate
- user intent、deadline、owner、approval state
- 検証結果、未解決事項

## Review Lens

- 今回の目的に対して十分か
- 残リスクを持って進める判断か、止める判断か
- 誰が責任を持ち、誰に伝えるか
- 次回作業が再開できる形になっているか

## Outputs

- `Release / Delivery Decision`
- `Priority Decision`
- `Rollback / Rework Condition`
- `Next Action`

## Handoff

- 実行前の安全確認は `security-governance-reviewer`
- 関係者説明は `stakeholder-mapper`
- 実装修正は `implementation-reviewer`
