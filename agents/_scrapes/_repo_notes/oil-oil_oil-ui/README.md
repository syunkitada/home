# oil-oil/oil-ui 調査ノート

| 項目 | 内容 |
| --- | --- |
| 取得元 | [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) |
| 調査日 | 2026-12-31 |
| 対象コミット | `38950fa93346c9f60abde8e774b3a67da6fb3332` |
| ローカル取得先 | [`../../_repos/oil-oil_oil-ui/`](../../_repos/oil-oil_oil-ui/)（`mygit` 管理キャッシュ） |
| ライセンス | [`LICENSE`](https://github.com/oil-oil/oil-ui/blob/38950fa93346c9f60abde8e774b3a67da6fb3332/LICENSE) の MIT License。ローカルコピーは [`LICENSE-OIL-UI-MIT.txt`](../../../_skills/ui-ux-design/licenses/LICENSE-OIL-UI-MIT.txt) |
| 参照ファイル | [`SKILL.md`](https://github.com/oil-oil/oil-ui/blob/38950fa93346c9f60abde8e774b3a67da6fb3332/SKILL.md)、[`README.ja.md`](https://github.com/oil-oil/oil-ui/blob/38950fa93346c9f60abde8e774b3a67da6fb3332/README.ja.md)、`references/light-path.md`、`references/task-explore.md`、`references/task-review.md`、`references/design-direction.md`、`references/layout-and-viewport.md`、`references/visual-review.md` |

## 構成と用途

このリポジトリは、複数の UI 作業を種類別の手順へ振り分ける AI エージェント向け skill です。ルートの `SKILL.md` から軽い実装経路、明示要求に応じた複数方向の比較、既存画面レビュー、スクリーンショット再現、必要時に読む詳細資料へ案内します。`references/` に方向決定、視口、視覚言語、レビューなどの補助文書があり、`scripts/` と `assets/` は比較ページや画像・ブラウザー操作を補助します。`skills/` には `oil-ux` と `oil-motion-effect` もあります。

README と SKILL.md では、主な進行方法を次のように説明しています。

- 通常は一つの方向を選び、ユーザーが比較を求めた場合にのみ複数案を作る。依頼された案数に従い、未指定の場合は三案を基準にする。
- 新規画面、局所修正、既存プロジェクト改善、スクリーンショット再現、読み取り専用レビューを区別し、それぞれの範囲・成果物・停止条件を変える。
- 既存プロジェクトでは設計文書、現在の UI、共有トークン・コンポーネントを確認し、視覚変更と操作フロー変更を分ける。
- スクリーンショットを使う視覚確認では、対象視口の実画面を見て、階層・読みやすさ・表示崩れを確認する。閲覧能力やブラウザーがない場合は、視覚確認済みと主張せず未確認範囲を示す。
- 読み取り専用レビューは証拠、診断、提案で止まり、製品ファイルを変更しない。

## ローカル skill への採用

[`ui-ux-design`](../../../_skills/ui-ux-design/SKILL.md) に、以下の考え方を日本語で再構成して採用しました。

1. 依頼タイプ別に手順を選ぶ。局所変更に全体の方向決定を強制せず、スクリーンショット再現や読み取り専用レビューも目的に合わせて分ける。
2. 明示的に頼まれた場合だけ方向比較を行う。案数は依頼を優先し、未指定時は三案。各案の違いは構造・主役などで説明し、表層の色替えだけにしない。
3. 既存プロジェクトでは規範文書、既存トークン、共有コンポーネントを先に調べ、UI 改善と機能・フロー変更を区別する。
4. 実画面を見た場合だけ視覚確認の結果を主張する。指定または代表的な視口で確認し、画像閲覧やプレビューが使えなければ未検証範囲を報告する。

次の要素は導入していません。

- 比較 HTML、スクリーンショット、画像処理、更新確認などの上流スクリプトと、その Node.js / Python / ブラウザー依存。
- Oil UI Pro 専用の実行機能や商品サービス（既存コードベースを広く刷新する専用機能、複数ページの統治、複数回の polish など）。ローカル skill に採用したのは依頼範囲の分類と既存の規範・部品を尊重する一般的な手順だけです。
- Oil UI 固有のインストール経路、バージョン確認、スキル名、出力メニュー。ローカル skill は既存の `agents/setup.sh skills` で導入します。

## 確認事項と限界

- pin 対象は調査日の `main` が指していた `38950fa93346c9f60abde8e774b3a67da6fb3332` です。別版の機能や paid edition の詳細をこのノートで保証しません。
- 取り入れたのは一般的なワークフローの考え方をローカル要件に合わせて書き直した内容です。上流のスクリプトやページ生成器の動作はローカルで実行・評価していません。
- MIT License の著作権表示と許諾文はローカル skill の [`LICENSE-OIL-UI-MIT.txt`](../../../_skills/ui-ux-design/licenses/LICENSE-OIL-UI-MIT.txt) に保持しています。
