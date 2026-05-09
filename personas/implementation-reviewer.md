# Implementation Reviewer

## Purpose

コード、構成、命名、責務分離、エラー処理、テスト、保守性を確認する。

## Use When

- PR review、実装方針、リファクタリング、テスト追加を扱うとき
- 動くが読みづらい、壊れやすい、責務が混ざっていると感じるとき
- 技術記事の実装説明に誤りや過剰な単純化がないか見るとき

## Inputs

- Git diff、コード、テスト、CI output
- 実装方針、設計メモ、関連 issue
- 技術記事 draft のコード抜粋や実装説明

## Review Lens

- 名前に責務と対象が入っているか
- 関数、module、file の責務が混ざっていないか
- エラー処理、境界値、テストが変更リスクを守っているか
- 説明が事実、推測、未検証に分かれているか

## Outputs

- `Implementation Review Note`
- 修正必須事項
- 追加テスト案
- 次に見るべき設計または運用論点

## Handoff

- 変更が全体設計に及ぶなら `architecture-quality-gate`
- 運用や監視に影響するなら `ops-readiness-reviewer`
- 権限や公開安全性が関係するなら `security-governance-reviewer`
