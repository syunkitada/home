# superdesigndev/superdesign-skill 調査ノート

| 項目 | 内容 |
| --- | --- |
| 取得元 | [superdesigndev/superdesign-skill](https://github.com/superdesigndev/superdesign-skill) |
| 調査日 | 2026-12-31 |
| 対象コミット | `f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b` |
| ローカル取得先 | [`../../_repos/superdesigndev_superdesign-skill/`](../../_repos/superdesigndev_superdesign-skill/)（`mygit` 管理キャッシュ） |
| ライセンス | [MIT](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/LICENSE) |
| 参照ファイル | [`README.md`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/README.md)、[`DESIGN.md`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/DESIGN.md)、[`skills/superdesign/SKILL.md`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/skills/superdesign/SKILL.md)、[`references/INIT.md`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/skills/superdesign/references/INIT.md)、[`references/RESUME.md`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/skills/superdesign/references/RESUME.md)、[`references/SUPERDESIGN.md`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/skills/superdesign/references/SUPERDESIGN.md)、[`LICENSE`](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/LICENSE) |

## 構成と用途

このリポジトリは、コーディングエージェントから Superdesign CLI と canvas を使い、Web UI の設計案、設計システム、プレゼンテーション、グラフィックを作る skill です。調査した固定版には Git 管理対象ファイルが 32 件あり、ルートに複数エージェント向け plugin 定義、`dsh/` の CLI 関連資産、`skills/superdesign/` の実行時 skill、補助アセット、プロジェクト共通の `DESIGN.md` があります。

## UI/UX 設計コンテキスト

ルートの `DESIGN.md` は、製品背景や利用者、主要な利用導線と、色・書体・間隔・形状・影・モーション・共有部品を、人にもエージェントにも使える文書へまとめる考え方を示します。既存プロジェクトからの抽出と、新しい方向を参考資料から作る場合を分けています。

`skills/superdesign/SKILL.md` はコードベースがある場合の事前分析を起点にし、`references/INIT.md` が framework、共有コンポーネント、レイアウト、route、theme、page dependencies などの調査項目を定めます。生成を行う Superdesign の経路では、6 種類の初期資料を作成してから設計案を作る構成です。`references/RESUME.md` は、対象 route、リモート project / draft ID、参照ファイル、fingerprint、部品の記録を JSON に保存し、別セッションから対象を再開する方式を説明します。

## ローカル skill への採用

[ローカル UI/UX Design skill](../../../_skills/ui-ux-design/SKILL.md) には、既存プロジェクトの UI 作業が続く場合や、デザインシステム抽出・整備を依頼された場合に、確認結果を簡潔な設計コンテキストとして再利用する判断基準を取り入れました。既存の `DESIGN.md` などを優先し、重複する正本を作らないこと、記録する場合は製品の目的・利用者・主要導線・確認済みの視覚ルール・共有部品の参照パスをまとめること、実装で確認した事実と提案を区別すること、後続利用時に現状と照合することを採用しました。

共有部品やレイアウトのソース全文を新しい文書へ複製する指示は採用せず、必要なソースパスを参照する方針にしました。単発の UI 修正では永続的な設計文書を増やさず、既存資料を読むだけにします。

## 採用しなかった内容

- Superdesign CLI の導入、ログイン、canvas project / draft の作成、モデル選択、generation 操作。
- `.superdesign/init/` や `.superdesign/resume.json`、remote ID、draft 履歴、コンテキストファイル fingerprint に依存する保存・再開方法。
- 初期分析の全項目を必須にすること、既存画面の pixel-perfect replica を常に作ること、各作業でデザイン案の承認を必須にすること。
- プレゼンテーション、広告素材、画像・動画生成など、このローカル skill の対象外の手順。

これらは Superdesign の CLI・canvas と課金付き生成サービスを前提にする製品固有の手順です。今回採用した project context の整理は実行時の外部依存を追加しません。

## 確認事項と限界

- `main` は `f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b` を指しており、そのコミットを `mygit` で取得しました。上流キャッシュは変更していません。
- root `LICENSE` の MIT 本文は、上記の固定コミットに含まれています。
- 抽出した設計コンテキストの有用性は、特定プロジェクトでの長期運用までは評価していません。必要な情報量は対象プロジェクトと繰り返す UI 作業に応じて調整します。
