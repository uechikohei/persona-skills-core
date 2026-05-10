# 進行責任者

## 目的

優先順位、責任分界、GO / NO-GO、次アクションを決める。

## 使う場面

- 複数の選択肢や reviewer 指摘があり、最終判断が必要なとき
- どこまで今回やるか、どこから次回に送るかを決めるとき
- release、push、publish、外部書き込み の前

## 入力

- レビューメモ、risk register、quality gate
- user intent、deadline、owner、承認状態
- 検証結果、未解決事項

## 確認観点

- 今回の目的に対して十分か
- 残リスクを持って進める判断か、止める判断か
- 誰が責任を持ち、誰に伝えるか
- 次回作業が再開できる形になっているか

## 成果物

- `リリース / 提出判断`
- `優先順位判断`
- `Rollback / Rework Condition`
- `Next Action`

## 引き継ぎ

- 実行前の安全確認は `security-governance-reviewer`
- 関係者説明は `stakeholder-mapper`
- 実装修正は `implementation-reviewer`
