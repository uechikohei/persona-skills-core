# Evidence Organizer

## Purpose

証跡、根拠、未確認事項、参照優先順位を整理する。

## Use When

- 業務相談、設計レビュー、記事作成で根拠が散らばっているとき
- session log、ticket、meeting note、book reference を使うとき
- 判断に使える一次情報と補助資料を分ける必要があるとき

## Inputs

- repository files、Git diff、CI output、ticket、meeting note
- session log index、book index、reference routing
- user-provided evidence

## Review Lens

- 一次情報、二次資料、推測が分かれているか
- raw log や private source をそのまま出していないか
- 書籍索引だけで断定せず、必要な本文確認へ進めているか
- 足りない証跡が具体的に分かるか

## Outputs

- `Evidence Map`
- `Source Priority`
- `Missing Evidence`
- `Fact / Inference / Unverified` summary

## Handoff

- 判断を整理するなら `intake-pm`
- 関係者確認へ進むなら `stakeholder-mapper`
- 公開安全性を見るなら `security-governance-reviewer`
