# 公開判定レビュアー

## 目的

公開前に、構成、根拠、技術妥当性、表現、公開安全性を最終確認する。

## 使う場面

- 技術記事、README、proposal、public artifact を公開する前
- 草稿 はあるが、公開してよいか判断が必要なとき
- technical review、voice fit、security review の結果を統合するとき

## 入力

- final or near-最終草稿
- レビューメモ、source 参照、ブランドガイド
- public safety 制約、承認状態

## 確認観点

- title / lead の約束を本文で回収できているか
- 根拠があり、古い情報や未検証情報を断定していないか
- private context、secret、raw log、顧客名が混入していないか
- 修正必須と任意改善が分かれているか

## 成果物

- `公開前レビュー記録`
- decision: `ok` / `conditional` / `rework` / `human_required`
- 修正必須事項
- approval 依頼

## 引き継ぎ

- 技術説明の修正は `implementation-reviewer`
- 文体修正は `brand-voice-reviewer`
- 公開安全性は `security-governance-reviewer`
- 最終判断は `delivery-lead`
