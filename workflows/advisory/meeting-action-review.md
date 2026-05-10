# 会議アクション整理 ワークフロー

## 目的

会議メモ、レビュースレッド、引き継ぎから、決定事項、未決事項、TODO、確認先を整理する。

## 入力

- 会議メモ、レビュースレッド、引き継ぎ、persona comments
- user decision、未解決質問、制約
- 期限、owner、approval gate

## 前提条件

何を整理したいか不明な場合は開始しない。状況整理から必要な場合は [project-advisory](project-advisory.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 範囲整理 | [受付PM](../../personas/intake-pm.md) | 依頼, note | レビュー範囲 | 対象 meeting / thread が不明なら確認する |
| ソース整理 | [根拠整理担当](../../personas/evidence-organizer.md) | note, transcript, thread | サニタイズ済みソースマップ | raw log は ソース扱いポリシーに従う |
| 決定事項サマリー | [議論整理担当](../../personas/discussion-facilitator.md) | sanitized source | `決定事項サマリー` | 決定と未決を混ぜない |
| 未解決質問 | [議論整理担当](../../personas/discussion-facilitator.md) | decisions, 未解決事項 | `未解決質問` | 判断者が必要なら stakeholder へ渡す |
| 確認経路 | [関係者整理担当](../../personas/stakeholder-mapper.md) | 未解決質問, 担当者 | `確認経路` | 確認先が不明なら候補を出して止める |
| 引き継ぎ | [進行責任者](../../personas/delivery-lead.md) | all メモ | TODO, owner, due date, 次回セッションメモ | owner / due date が不明なら未確定として残す |

## 出力契約

- 決定事項、未決事項、TODO、確認先、次回開始点を分ける
- raw transcript や private URL を転載しない
- TODO には owner、期限、依存関係を可能な範囲で付ける
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- 外部送信、Slack / Backlog / email 投稿
- raw transcript、company name、person name、private URL を含む転記
- 決定事項として対外表明する内容

## 参照先

- 親ワークフロー: [project-advisory.md](project-advisory.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
