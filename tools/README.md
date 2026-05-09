# Tools

`tools/` は、workflow から再利用する capability の置き場です。

Tool は特定の skill に従属しません。複数 workflow で使う checklist、policy、script、template を、capability 単位で置きます。

## Current Tools

| Tool | Purpose |
|---|---|
| [source-policy](source-policy/README.md) | private source、raw log、secret、local path を扱うときの安全境界 |
| [publication-review](publication-review/README.md) | 公開前 gate の checklist と record template |

## 配置ルール

- tool は 1 directory 1 capability にする
- workflow 全体を tool に入れない
- persona 本文を tool に入れない
- project 固有の local path、raw log、secret、PDF本文を tool に書かない
- 移行元 kit に同じ名前の tool がある場合は、root `tools/` を active source of truth とする
