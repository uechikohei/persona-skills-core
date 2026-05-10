# プロジェクト相談 ワークフロー

## 目的

業務プロジェクトや日々の進め方について、事実、証跡、確認先、リスク、次アクションを整理する。

## 入力

- ユーザー相談、会議メモ、ticket、引き継ぎ、Slack / Backlog 下書き
- repository、Git diff、CI 出力、運用証跡
- 期限、関係者、承認条件、公開範囲

## 手順

| 手順 | 担当 | 入力 | 成果物 | 停止条件 |
|---|---|---|---|---|
| ヒアリング | [受付PM](../../personas/intake-pm.md) | user 依頼 | 事実 / 推測 / 未検証の切り分け, 未解決質問 | 目的、期限、相談範囲が曖昧なら確認で止める |
| 根拠整理 | [根拠整理担当](../../personas/evidence-organizer.md) | ticket, メモ, repo, log | `根拠マップ`, missing 根拠 | private source をそのまま転載しない |
| 状況マップ | [議論整理担当](../../personas/discussion-facilitator.md) | hearing, 根拠 | 決定事項サマリー, 未解決事項 | 論点が多い場合はここで一度圧縮する |
| 関係者整理 | [関係者整理担当](../../personas/stakeholder-mapper.md) | situation, 担当者, 影響 | `関係者マップ`, 確認経路 | 誰に確認するか不明なら確認先候補を出して止める |
| リスクレビュー | [設計品質ゲート担当](../../personas/architecture-quality-gate.md), [セキュリティ / ガバナンスレビュアー](../../personas/security-governance-reviewer.md) | 根拠, 影響, 制約 | リスク一覧, 停止条件 | security、secret、外部書き込み は人間承認|
| 文面整理 | [ブランド文体レビュアー](../../personas/brand-voice-reviewer.md) | audience, decision, risk | Slack / Backlog / proposal草稿 | 相手に出す文面は事実と依頼を分ける |
| 次アクション | [進行責任者](../../personas/delivery-lead.md) | all メモ | next action, 担当者、期限、代替案 | 判断できない場合は必要な追加証跡を明記する |

## 出力契約

- 相談結果は、判断、確認先、根拠、次アクションに分ける。
- 重要な助言では、どの 根拠 を再確認すべきかを書く。
- private source、顧客名、account ID、raw log は出力に含めない。
- 仕事上の助言は、具体的な next action または confirmation question で終える。

## 人間承認が必要な操作

- 外部送信、Slack / Backlog / email 投稿
- cloud、DNS、secret、GitHub settings、利用者向け system の変更
- company name、person name、private URL を含む内容の転載

## 参照先

- チーム: [プロジェクト相談チーム](../../personas/teams/project-advisory.md)
- 進行環境: [プロジェクト相談の進行環境](../../personas/environments/project-advisory.md)
- 公開用役割: [personas](../../personas/README.md)
- ソース扱いポリシー: [tools/source-policy](../../tools/source-policy/README.md)
- Custom Pack のソース参照ルーティング: Custom Pack 側で提供する
