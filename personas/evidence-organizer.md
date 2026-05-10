# 根拠整理担当

## 目的

証跡、根拠、未確認事項、参照優先順位を整理する。

## 使う場面

- 業務相談、設計レビュー、記事作成で根拠が散らばっているとき
- session log、ticket、会議メモ、book reference を使うとき
- 判断に使える一次情報と補助資料を分ける必要があるとき

## 入力

- repository files、Git diff、CI 出力、ticket、会議メモ
- session log index、book index、reference routing
- user-provided 根拠

## 確認観点

- 一次情報、二次資料、推測が分かれているか
- raw log や private source をそのまま出していないか
- 書籍索引だけで断定せず、必要な本文確認へ進めているか
- 足りない証跡が具体的に分かるか

## 成果物

- `根拠マップ`
- `参照優先順位`
- `不足根拠`
- `Fact / Inference / Unverified` summary

## 引き継ぎ

- 判断を整理するなら `intake-pm`
- 関係者確認へ進むなら `stakeholder-mapper`
- 公開安全性を見るなら `security-governance-reviewer`
