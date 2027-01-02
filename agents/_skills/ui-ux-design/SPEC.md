# UI/UX Design skill の保守契約と出典

このファイルは、上流の UI/UX skill をローカルで再利用するための保守契約です。実行時の指示は [SKILL.md](./SKILL.md) にあります。

## 適用範囲

UI/UX の設計、実装、レビューに、上流のローカル検索データとガイドラインを使います。skill の入口は `SKILL.md`、検索対象は `data/`、検索・デザインシステム生成は `scripts/`、詳細な文章ルールは `references/` が担います。

## 外部参考資料

| 取得元 | 固定リビジョン | ローカル取得先 | 流用した内容 |
| --- | --- | --- | --- |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6)<br>[調査ノート](../../_scrapes/_repo_notes/nextlevelbuilder_ui-ux-pro-max-skill/README.md) | `c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6` | [`_repos/`](../../_scrapes/README.md) の mygit 管理キャッシュ | `.claude/skills/ui-ux-pro-max/` の `SKILL.md` は日本語に翻訳。`data/` と `references/` はそのままコピー。`scripts/` は上流を基にローカル名表記と、単独配置で上流リポジトリや未同梱補助スクリプトに依存する保守テストの skip 条件を調整。`licenses/LICENSE-NEXTLEVEL-MIT.txt` に上流 root の `LICENSE` を保持 |
| [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070)<br>[調査ノート](../../_scrapes/_repo_notes/anthropics_skills/README.md) | `719bc4d770751e89b8937629f83a2f87bcdef070` | [`_repos/`](../../_scrapes/README.md) の mygit 管理キャッシュ | `skills/frontend-design/SKILL.md` から、題材に沿うデザイン計画、計画の自己批評、画面文言の指針を採用。付属の `LICENSE.txt` は Apache 2.0（`licenses/LICENSE-ANTHROPIC-APACHE-2.0.txt` に保持） |
| [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui/tree/38950fa93346c9f60abde8e774b3a67da6fb3332)<br>[調査ノート](../../_scrapes/_repo_notes/oil-oil_oil-ui/README.md) | `38950fa93346c9f60abde8e774b3a67da6fb3332` | [`_repos/`](../../_scrapes/README.md) の mygit 管理キャッシュ | 依頼タイプでの手順選択、明示依頼時だけの方向比較、既存プロジェクトの規範・部品の確認、スクリーンショットを根拠にした視覚確認と未検証範囲の報告。`LICENSE` は MIT（`licenses/LICENSE-OIL-UI-MIT.txt` に保持） |
| [superdesigndev/superdesign-skill](https://github.com/superdesigndev/superdesign-skill/tree/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b)<br>[調査ノート](../../_scrapes/_repo_notes/superdesigndev_superdesign-skill/README.md) | `f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b` | [`_repos/`](../../_scrapes/README.md) の mygit 管理キャッシュ | `DESIGN.md`、`skills/superdesign/SKILL.md`、`references/INIT.md` などから、確認済みの製品・導線・トークン・共有部品の情報を簡潔に再利用する考え方を採用。Superdesign の CLI / canvas や remote draft state は持ち込まない。固定版の `LICENSE` は [MIT](./licenses/LICENSE-SUPERDESIGN-MIT.txt)（[上流](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b/LICENSE)） |

上流リポジトリ全体は `agents/_scrapes/` でコミット固定して保管します。この skill はそのキャッシュを実行時依存にせず、必要なファイルをこのディレクトリに保持します。

## 変更の契約

- ローカル `SKILL.md` は上流 skill の適用条件、検索手順、制約を保って日本語に翻訳し、題材に沿うデザイン計画・自己批評・画面文言の指針を追加します。CLI フラグ、ファイルパス、domain / stack 名などの識別子は変更しません。
- ローカルの skill 名は `ui-ux-design` です。上流の識別子は出典としてのみ記録します。Anthropic、Oil UI、Superdesign の素材は出典を明記して一部の指針を改変採用したもので、各上流の公式 skill を名乗るものではありません。
- `data/` と上流由来の `references/` は Next Level Builder の固定コミットを基礎にします。内容を補正する場合は、下の「ローカルデータ補正」に対象、根拠、実行時の影響を記録します。`references/` 内の資料は上流の言語のままです。`scripts/` は同コミットを基に、ローカル名称の表記と、単独 skill 配置に含まれない上流リポジトリや補助スクリプトを前提にする保守テストの skip 条件を調整しています。さらに `design_system.py` には、プロジェクトごとの保存をプロセス間ロックで直列化し、`--force` なしの既存 master / token を保護して部分更新を避けるローカル対策があります。保存中に外部 writer と競合して token を保存できない場合は `partial` として警告します。これらのローカル差分と関連テストは、上流同期時にコピー元との差分を確認して維持します。Oil UI と Superdesign からは手順の考え方だけを改変して採用し、各上流の実行スクリプトや canvas / draft 管理を実行時依存として持ち込みません。
- `README.md` と各ディレクトリ内の `README.md` は、このリポジトリの構成説明として追加しています。実行内容には含まれません。
- 上流ファイルを更新するときは、`agents/_scrapes/mygit.lock.yaml` の固定コミットと差分を確認し、コピー元とコピー先の内容を照合してから更新します。
- 配布経路は `./agents/setup.sh skills` によるローカル共通 skill のシンボリックリンクです。上流 CLI は使いません。
- Python スクリプトは Python 3 の標準ライブラリで実行できる構成です。データファイルは `scripts/` から相対参照されます。

## ローカルデータ補正

- 2027-01-02: `data/products.csv` と `data/ui-reasoning.csv` の `Telemedicine Platform` で、スタイル優先順を `Neumorphism + Accessible & Ethical` から `Accessible & Ethical + Neumorphism` に変更しました。`design_system.py` は有効なスタイル参照のうち最初のものを選び、変更前の生成結果は `neumorphism` でした。`styles.csv` は Neumorphism を critical accessibility が必要な用途に推奨せず、高いアクセシビリティリスクを記録しています。一方 Accessible & Ethical は healthcare を対象に含みます。このローカル順序にすると、生成結果の主スタイルは Accessible & Ethical になります。
- 上流の固定コミットと `agents/_scrapes/` の内容は変更していません。上流同期時はこのローカル補正を再確認し、根拠がなくなった場合のみ差分を解消します。

## ライセンス

各ライセンス本文と簡潔な適用対象は [`licenses/README.md`](./licenses/README.md) にまとめています。

- [`licenses/LICENSE-NEXTLEVEL-MIT.txt`](./licenses/LICENSE-NEXTLEVEL-MIT.txt) は Next Level Builder 由来の素材に対する MIT License を保持します。
- [`licenses/LICENSE-ANTHROPIC-APACHE-2.0.txt`](./licenses/LICENSE-ANTHROPIC-APACHE-2.0.txt) は、Anthropic `frontend-design` の固定版に付属する `LICENSE.txt` のコピーです。ローカル `SKILL.md` には同 skill の指針を改変して取り入れた箇所があり、ファイル先頭に改変元の通知を置いています。
- [`licenses/LICENSE-OIL-UI-MIT.txt`](./licenses/LICENSE-OIL-UI-MIT.txt) は、Oil UI の固定版に付属する `LICENSE` のコピーです。ローカル `SKILL.md` には、同 skill の依頼振り分けと視覚確認の手順を改変して採用した箇所があります。
- [`licenses/LICENSE-SUPERDESIGN-MIT.txt`](./licenses/LICENSE-SUPERDESIGN-MIT.txt) は Superdesign skill の固定版に付属する root `LICENSE` のコピーです。ローカル `SKILL.md` には、プロジェクト設計コンテキストを必要に応じて再利用する考え方を改変して採用した箇所があります。
- この skill は複数の上流由来の内容を含むため、再配布時には各素材に対応するライセンス条件と著作権表示を保持します。
