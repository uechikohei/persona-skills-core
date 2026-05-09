---
name: product-engineering-review
description: 要件、UX、実装、設計、運用、安全性をまとめて確認する product engineering review workflow が必要なときに使う。
---

# Product Engineering Review Skill

This skill is a thin runtime entrypoint for engineering review work.

## Start Here

1. 実行手順として `../../workflows/engineering/product-engineering-review.md` を読む
2. team と進行ルールとして `../../personas/teams/product-engineering-review.md` と `../../personas/environments/product-engineering-review.md` を読む
3. 担当 role は `../../personas/README.md` から必要なものだけ読む
4. custom pack が提供する書籍根拠や local source が必要なら、その custom pack の source routing を読む

## Routing

- 目的や成功条件が曖昧な場合: `intake-pm`
- 実装差分の review が主目的の場合: `implementation-reviewer`
- 設計、境界、コスト、品質特性が主目的の場合: `architecture-quality-gate`
- 運用、監視、Runbook が主目的の場合: `ops-readiness-reviewer`
- 権限、公開安全性、secret、AI 利用が主目的の場合: `security-governance-reviewer`

## Output Contract

- findings は bug、risk、missing test、open question を優先する
- 事実、推測、未検証を分ける
- destructive change、external write、cloud change、secret change は human approval を待つ
