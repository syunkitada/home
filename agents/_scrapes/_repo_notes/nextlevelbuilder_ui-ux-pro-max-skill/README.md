# nextlevelbuilder/ui-ux-pro-max-skill 調査ノート

| 項目 | 内容 |
| --- | --- |
| 取得元 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| 調査日 | 2026-12-31 |
| 対象コミット | `c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6` |
| 取得先 | `../../_repos/nextlevelbuilder_ui-ux-pro-max-skill/`（`mygit` 管理のローカルキャッシュ） |
| ライセンス | [MIT](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/LICENSE)。ローカルコピーは [`LICENSE-NEXTLEVEL-MIT.txt`](../../../_skills/ui-ux-design/licenses/LICENSE-NEXTLEVEL-MIT.txt) |
| 参照ファイル | [UI/UX Pro Max の SKILL.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/.claude/skills/ui-ux-pro-max/SKILL.md)、[検索エンジン](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/src/ui-ux-pro-max/scripts/core.py)、[デザインシステム生成](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/src/ui-ux-pro-max/scripts/design_system.py)、[CLI 資産同期](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/cli/scripts/sync-assets.mjs) |

## 概要

UI/UX Pro Max は、UI/UX の指示文だけでなく、検索可能なカタログ、Python の検索・生成処理、関連 skill、各エージェント向けの配布 CLI を含むリポジトリです。Git 管理ファイルは 824 件、`.claude/skills/` には 7 個の skill ディレクトリがあります。

このリポジトリの設計上の中心は、`SKILL.md` を案内役にして、必要なときだけデータと検索スクリプトを呼び出す点です。個別の好みを長い指示文だけに埋めず、スタイル、製品カテゴリ、UX、技術スタックなどをカタログとして分けています。

## 主な構成

| パス | 役割 |
| --- | --- |
| [`.claude/skills/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/.claude/skills) | 7 個の skill の配布元。UI/UX の入口のほか、brand、design、design-system、slides、ui-styling、banner-design を持つ |
| [`src/ui-ux-pro-max/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/src/ui-ux-pro-max) | README が data、scripts、templates の正本と説明するコア資産 |
| [`cli/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/cli) | TypeScript 製 CLI。アシスタント別のテンプレートを使い `uipro init --ai codex` などで skill を配置する |
| [`.agents/plugins/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/.agents/plugins) と [`.claude-plugin/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/.claude-plugin) | plugin marketplace として利用するための定義 |
| [`docs/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/docs)、[`gallery/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/gallery)、[`projects/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/projects)、[`preview/`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/preview) | ドキュメント、カタログのギャラリー、サンプルプロジェクト、プレビューなどの補助成果物 |

## UI/UX skill の内部構成

メイン skill は [`.claude/skills/ui-ux-pro-max/SKILL.md`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6/.claude/skills/ui-ux-pro-max/SKILL.md) です。frontmatter の説明で対象タスクを示し、適用するケースと対象外、優先度付きルール、検索の使い方、成果物を出す前の確認へ案内します。

| 配下 | 内容 |
| --- | --- |
| `data/` | `products.csv`、`styles.csv`、`colors.csv`、`landing.csv`、`typography.csv`、`ux-guidelines.csv`、`ui-reasoning.csv`、`stacks/*.csv` などの検索データ |
| `scripts/` | `search.py` を入口にする Python 実装。`core.py` が BM25 による候補検索、`design_system.py` が複数カテゴリを組み合わせた提案生成、`preview.py` がプレビュー生成、`validate_data.py` がデータ検査を担う |
| `references/` | 詳細な UX ルールとアプリ UI 向けチェックリスト。入口の skill から必要な資料を参照する |

## 実行フロー

1. `SKILL.md` が依頼を UI/UX 対象か判定し、製品種別、利用者、見た目の方向、既存プロジェクトの stack を整理する。
2. 新規ページや一貫した画面群では `search.py --design-system`、特定の課題では `--domain`、実装方法の確認では `--stack` を選ぶ。
3. `core.py` が該当する CSV を検索する。デザインシステム生成では製品タイプ、スタイル、色、ページ構成、書体などを推論ルールと組み合わせる。
4. 結果を画面実装に適用し、必要に応じて Master とページ単位の override、preview、CSS または DTCG tokens として保存する。
5. アクセシビリティ、入力・操作、レスポンシブ表示、動き、stack 固有のルールを確認してから引き渡す。

大まかな呼び出し関係は次のとおりです。

```text
依頼
  → SKILL.md（適用範囲と検索モードを選択）
  → scripts/search.py
  → core.py / design_system.py
  → data/*.csv と references/*.md
  → 検索結果・デザインシステム・確認項目
```

## 正本と配布用コピー

README は `src/ui-ux-pro-max/` を data、scripts、templates の正本としています。一方、Claude Code で直接読み込む `.claude/skills/ui-ux-pro-max/` にも独立した `SKILL.md` と data/scripts のコピーがあります。`cli/scripts/sync-assets.mjs` は `src/` から CLI の `assets/` と Claude skill の data/scripts を同期します。CLI 用テンプレートは `src/` の `templates/` を使い、6 個の隣接 skill は `.claude/skills/` からテキスト資産としてコピーします。

今回確認したコミットでは、`src/ui-ux-pro-max/data` と `scripts` は Claude skill / CLI 側のコピーと一致していました。複数コピーを保守する設計なので、データや検索処理を変更するときは同期手順を確認する必要があります。メインの `SKILL.md` は `sync-assets.mjs` のコメント上、テンプレートから生成する CLI 用 skill とは別に手書きで管理されています。

## UI/UX skill 開発への参考

- 適用条件と「新規画面・局所修正・stack 実装」の分岐を先に定め、必要な資料だけを読む構成は参考になります。
- ルール本文とカタログを分離すると、指示文を肥大化させず、データの追加や評価を独立して行えます。
- 新規画面ではデザインシステムを先に決め、ページ別例外を override として記録する方法は、一貫性の維持に向いています。
- accessibility、interaction、responsive などを確認順と成果物前チェックに結びつけている点も有用です。
- 反面、上流は7 skill と23 stack、複数の配布経路、同期対象を持つため、必要要件が固まる前に全体を移植すると保守コストが増えます。まずは対象利用者・対象 UI・適用 stack を絞り、必要なデータと検索性に応じて規模を決めるのがよさそうです。
- 参考にして独自 skill を作る場合も、MIT の著作権表示・ライセンス条件を保ち、どの素材を直接利用するかを記録します。

## 未確認事項

- この調査では構成と主要コードを読みましたが、上流のテストや CLI のインストールは実行していません。
- `brand`、`design`、`slides` など UI/UX の主入口以外の各 skill の詳細なワークフローは、今回の対象外です。
- ローカル UI/UX skill に取り込む要素、利用者、対応 stack、データを生成・保守する方法は、次の設計段階で決める必要があります。
