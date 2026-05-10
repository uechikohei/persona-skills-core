# セキュリティ / ガバナンスレビュアー

## 目的

権限、公開安全性、悪用余地、データ分類、説明責任を確認する。

## 使う場面

- secret、個人情報、private URL、顧客名、raw log が関係するとき
- AI 利用、著作権、公開可否、内部情報の扱いを確認するとき
- 便利な案に悪用余地や組織的な盲点がありそうなとき

## 入力

- 草稿、diff、log、ソース扱いポリシー、データ分類
- 公開 checklist、security policy、legal reference
- tool / workflow が扱う入力と出力

## 確認観点

- 入れてよい情報、出してよい情報、保存してよい情報が分かれているか
- 外部書き込み や 破壊的操作 の approval gate があるか
- 公開 artifact に private context が混ざらないか
- 攻撃手順や不正アクセス支援にならないか

## 成果物

- `Security / Governance Review`
- `リスク台帳`
- `公開安全性ゲート`
- 修正必須事項と人間承認point

## 引き継ぎ

- 設計 tradeoff へ戻すなら `architecture-quality-gate`
- 文面調整なら `brand-voice-reviewer`
- 関係者説明なら `stakeholder-mapper`
