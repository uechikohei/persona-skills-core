# Source Policy

private source、raw log、secret、local path を扱う workflow は、この policy を先に確認します。

## Purpose

再利用可能な skill / workflow へ、公開できない情報を混ぜないための共通境界を定義する。

## Source Priority

1. 現在のユーザー指示
2. project-local instructions、README、design docs、ADR、ticket、meeting index
3. 現在の repository、Git diff、CI output、local runtime evidence
4. サニタイズ済み session note、handoff、meeting summary
5. 書籍、PDF、外部資料。project fact の証拠ではなく判断軸として使う
6. 最新性が必要な事実は現在の一次情報

## Ingestion Rules

- raw log より index / summary note を優先する
- raw JSONL / transcript は summary で不足するときだけ読む
- raw source を読んだ場合も、成果物へ出すのは短いサニタイズ済み事実だけにする
- source alias と確認日を残す。private URL と local absolute path は公開用 tracked file へ置かない
- project fact は `[事実]`、解釈は `[推測]`、未確認は `[未検証]` とする

## Never Store

- secret 値、token、API key、session cookie、exported vault data
- account ID、private URL、local absolute path、raw log、quarantine output
- company name、customer name、person name、email address。ただし mask 済み、または private repository scope で明示承認されたものを除く
- 長い transcript excerpt、PDF 本文、著作権上問題のある source text

## Masking

安定した placeholder を使う。

| Source | Placeholder |
|---|---|
| company / customer | `[COMPANY]`, `[CUSTOMER]` |
| private URL | `[PRIVATE_URL]` |
| local absolute path | `[LOCAL_PATH:<alias>]` |
| person | `[PROJECT_LEAD]`, `[REVIEWER]`, `[PERSON_N]` |
| organization / tenant | `[ORG_A]`, `[ORG_B]` |
| email address | `[EMAIL]` |
| account ID | `[ACCOUNT_ID]` |
| secret / token / password / cookie | `[SECRET]` |

## Approval Gates

次は human approval を待つ。

- external write、cloud change、secret change
- GitHub settings、DNS、customer-facing system の変更
- private source の転記、公開 repository への追加
- mask されていない company name、person name、private URL を含む出力
