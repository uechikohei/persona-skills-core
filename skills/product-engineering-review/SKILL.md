---
name: product-engineering-review
description: 要件、UX、実装、設計、運用、安全性をまとめて確認する プロダクトエンジニアリングレビューのワークフローが必要なときに使う。
---

# プロダクトエンジニアリングレビュー スキル

このスキルは、プロダクトエンジニアリングレビューを開始するための薄い実行入口です。

## 開始手順

1. 実行手順として `../../workflows/engineering/product-engineering-review.md` を読む
2. チームと進行ルールとして `../../personas/teams/product-engineering-review.md` と `../../personas/environments/product-engineering-review.md` を読む
3. 担当役割は `../../personas/README.md` から必要なものだけ読む
4. Custom Packが提供する書籍根拠や local source が必要なら、その Custom Pack のソース参照ルーティングを読む

## ルーティング

- 目的や成功条件が曖昧な場合: `intake-pm`
- 実装差分の review が主目的の場合: `implementation-reviewer`
- 設計、境界、コスト、品質特性が主目的の場合: `architecture-quality-gate`
- 運用、監視、Runbook が主目的の場合: `ops-readiness-reviewer`
- 権限、公開安全性、secret、AI 利用が主目的の場合: `security-governance-reviewer`

## 出力契約

- 指摘 は bug、risk、missing test、open question を優先する
- 事実、推測、未検証を分ける
- 破壊的変更、外部書き込み、cloud変更、secret変更 は人間承認を待つ
