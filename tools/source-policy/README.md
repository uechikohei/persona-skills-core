# ソース扱いポリシー

private source、raw log、secret、local path を扱う workflow は、この policy を先に確認します。

## 目的

再利用可能な skill / workflow へ、公開できない情報を混ぜないための共通境界を定義する。

## 参照優先順位

1. 現在のユーザー指示
2. project-local instructions、README、design docs、ADR、ticket、meeting index
3. 現在の repository、Git diff、CI 出力、ローカル実行時の根拠
4. サニタイズ済み session note、引き継ぎ、meeting summary
5. 書籍、PDF、外部資料。project fact の証拠ではなく判断軸として使う
6. 最新性が必要な事実は現在の一次情報

## 取り込みルール

- raw log より index / summary note を優先する
- raw JSONL / transcript は summary で不足するときだけ読む
- raw source を読んだ場合も、成果物へ出すのは短いサニタイズ済み事実だけにする
- source alias と確認日を残す。private URL と local absolute path は公開用 tracked file へ置かない
- project fact は `[事実]`、解釈は `[推測]`、未確認は `[未検証]` とする

## 保存しないもの

- secret 値、token、API key、session cookie、exported vault data
- account ID、private URL、local absolute path、raw log、quarantine 出力
- company name、customer name、person name、email address。ただし mask 済み、または private repository scope で明示承認されたものを除く
- 長い transcript excerpt、PDF 本文、著作権上問題のある source text

## マスク規則

安定した placeholder を使う。

| 対象 | プレースホルダー |
|---|---|
| company / customer | `[COMPANY]`, `[CUSTOMER]` |
| private URL | `[PRIVATE_URL]` |
| local absolute path | `[LOCAL_PATH:<alias>]` |
| person | `[PROJECT_LEAD]`, `[REVIEWER]`, `[PERSON_N]` |
| organization / tenant | `[ORG_A]`, `[ORG_B]` |
| email address | `[EMAIL]` |
| account ID | `[ACCOUNT_ID]` |
| secret / token / password / cookie | `[SECRET]` |

## 承認ゲート

次は人間承認を待つ。

- 外部書き込み、cloud変更、secret変更
- GitHub settings、DNS、利用者向け system の変更
- private source の転記、公開 repository への追加
- mask されていない company name、person name、private URL を含む出力
