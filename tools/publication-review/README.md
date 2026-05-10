# 公開前レビュー用ツール

公開前ゲートのチェックリストと記録テンプレートです。

## ゲート

| ゲート | 確認内容 |
|---|---|
| 編集ゲート | 読者、結論、構成、title / lead、paragraph、tone |
| 技術ゲート | 技術主張、再現性、検証結果、バージョン、現在性 |
| 安全性ゲート | secret、private source、個人情報、著作権、契約、利用規約 |

## 判定

| 判定 | 意味 |
|---|---|
| `ok` | 公開前ゲートを通過。人間承認後に公開作業へ進める |
| `conditional` | 軽微な修正または確認後なら進める |
| `rework` | 修正必須。公開作業へ進めない |
| `human_required` | AI だけで判断しない。人間確認が必要 |

## 公開前レビュー記録

```markdown
## 公開前レビュー記録

- artifact:
- 草稿path:
- reviewer:
- review date:
- decision: ok | conditional | rework | human_required
- publish_approved: false

### 編集ゲート
- status: ok | conditional | rework
- facts:
- 前提:
- unverified:
- required fixes:

### 技術ゲート
- status: ok | conditional | rework
- checked sources:
- facts:
- 前提:
- unverified:
- required fixes:

### 安全性ゲート
- status: ok | conditional | rework | human_required
- confidential information check:
- personal data / privacy check:
- copyright / citation check:
- terms / policy check:
-人間承認required:
- required fixes:

### 最終メモ
- remaining risk:
- next action:
```

`publish_approved: true` にできるのは、すべての gate が `ok` になり、人間が public repository への write、PR、または publish を承認した後だけです。

## 停止ルール

- secret、token、account ID、private URL、raw log、顧客名、個人情報が残っている
- private source や業務固有情報が artifact の中心になっている
- 契約、会社ルール、媒体ルール、利用規約の確認が必要だが未確認
- 第三者資料の長い引用や再配布に依存している
- 技術主張の主要部分が未検証で、断定表現を落とせない
