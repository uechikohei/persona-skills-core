# ツール

`tools/` は、ワークフローから再利用する能力の置き場です。

ツールは特定のスキルに従属しません。複数ワークフローで使うチェックリスト、ポリシー、スクリプト、テンプレートを、能力単位で置きます。

## 現在のツール

| ツール | 目的 |
|---|---|
| [source-policy](source-policy/README.md) | private source、raw log、secret、local path を扱うときの安全境界 |
| [publication-review](publication-review/README.md) | 公開前ゲートのチェックリストと記録テンプレート |

## 配置ルール

- tool は 1 directory 1 capability にする
- workflow 全体を tool に入れない
- persona 本文を tool に入れない
- project 固有の local path、raw log、secret、PDF本文を tool に書かない
- 移行元 kit に同じ名前の tool がある場合は、root `tools/` を active source of truth とする
