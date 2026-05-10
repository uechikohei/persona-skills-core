# 関係者合意形成 ワークフロー

## 目的

確認先、確認順、合意形成、期待値調整、説明方針を focused advisory として整理する。

## 入力

- decision memo、risk note、ticket、会議メモ、相談内容
- 関係者、owner、reviewer、承認者、期限
- 変更内容、影響範囲、未決事項

## 前提条件

目的、期限、影響範囲が分からない場合は開始しない。状況整理から必要な場合は [project-advisory](project-advisory.md) へ戻す。

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| 状況整理 | [議論整理担当](../../personas/discussion-facilitator.md) | 依頼, メモ | 決定事項サマリー, 未解決事項 | 論点が多い場合は一度整理する |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | ticket, 会議メモ, repo | `根拠マップ` | private source は ソース扱いポリシーに従う |
| 関係者マップ | [関係者整理担当](../../personas/stakeholder-mapper.md) | situation, 担当者, 影響 | `関係者マップ` | 誰が判断者か不明なら候補を出して止める |
| 確認経路 | [関係者整理担当](../../personas/stakeholder-mapper.md) | map, risks, deadline | `確認経路` | 先に合意すべき前提を明示する |
| 文面草稿 | [ブランド文体レビュアー](../../personas/brand-voice-reviewer.md) | audience, facts, 依頼 | message アウトライン or 草稿 | 外部送信は人間承認|
| 次アクション | [進行責任者](../../personas/delivery-lead.md) | all メモ | 担当者、期限、代替案 | 判断できない場合は追加証跡を明記する |

## 出力契約

- 判断者、相談相手、共有だけでよい相手を分ける
- 確認順、添付すべき根拠、依頼文面の骨子を出す
- 合意済み、未合意、未確認を混ぜない
- `[事実]` `[推測]` `[未検証]` を使い分ける

## 人間承認が必要な操作

- 外部送信、Slack / Backlog / email 投稿
- company name、person name、private URL を含む転記
- 利用者向け system や責任分界に関わる判断

## 参照先

- 親ワークフロー: [project-advisory.md](project-advisory.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- 公開用役割: [personas](../../personas/README.md)
