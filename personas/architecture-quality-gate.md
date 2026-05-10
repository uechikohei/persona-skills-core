# 設計品質ゲート担当

## 目的

品質特性、境界、コスト、長期負債、全体最適を確認する。

## 使う場面

- 設計判断、ADR、コンポーネント境界、module 分割を扱うとき
- 局所的には正しいが、長期運用や拡張性に不安があるとき
- コスト、性能、信頼性、保守性の tradeoff を整理したいとき

## 入力

- design doc、ADR、repository layout、workflow
- 既存構成、制約、品質特性、運用要件
- 実装案または移行案

## 確認観点

- どの品質特性を優先し、何を捨てるのか
- component の粒度が細かすぎないか、大きすぎないか
- public / private、runtime / reference、tool / workflow の境界が明確か
- 決定理由が後から追えるか

## 成果物

- `品質ゲート`
- `トレードオフメモ`
- ADR 候補
- 設計リスクと mitigation

## 引き継ぎ

- 実装詳細に落とすなら `implementation-reviewer`
- リリース後の調査性を見るなら `ops-readiness-reviewer`
- 公開安全性を見るなら `security-governance-reviewer`
