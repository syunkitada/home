# prose-writing の構成と保守契約

このファイルは `prose-writing` の適用範囲、設計判断、参考資料、保守方針を定義します。実行時の手順は [SKILL.md](./SKILL.md)、利用者向けの入口は [README.md](./README.md) に記載します。

## 適用範囲

自然言語で人が読む文章・文書の新規作成、編集、翻訳、要約、推敲を扱います。対象にはMarkdown文書、文書内のMermaid図、技術・プロダクト説明、障害速報、事後の障害レポート、チケット本文・コメント、Wiki、Slack投稿を含みます。アプリケーションコード、設定、一般的な構造化データ、エージェント用指示の作成は対象外です。

事実確認自体は必要に応じて `verification` と組み合わせます。文書をファイルとして作成・更新する実装依頼では、規模や明確さにかかわらず task-context で記録を開始・再開し、task-planning で計画してから prose-writing で編集します。コードベース全体を分析して依存グラフに沿った文書一式を生成することは、このskillの初版には含めません。

文書をファイルとして作成・更新する実装依頼では、task-planning の前にタスク記録を用意します。 [task-context](../task-context/SKILL.md)

## 公開インターフェース

| 項目 | 契約 |
| --- | --- |
| skill名 | `prose-writing` |
| 自動発動 | 自然言語の文章・文書を作成、編集、翻訳、要約、推敲する依頼に対して許可する |
| 対象外 | コード、設定、構造化データ、エージェント用指示の作成 |
| 任意モード | `write`、`edit`、`translate`、`summarize`、`polish` |
| 任意の形式 | `technical`、`product`、`incident-notice`、`incident-report`、`ticket`、`wiki`、`slack`、`markdown`、`mermaid` |
| 障害の報告形式の選択 | `report` を指定した場合は、報告の目的に合わせて `incident-notice` か `incident-report` を選ぶ |
| タイトルの言語 | 英語を標準とし、依頼で言語が指定されている場合や掲載先に言語規約がある場合はそれに従う |
| 省略時 | 依頼、素材、出力先、既存文書から本文の言語と、操作・形式を判定する |
| 外部依存 | なし。外部リポジトリは設計資料としてのみ参照する |

## 設計判断

### 媒体を横断する文章作成skillとする

既存の技術説明、プロダクト説明、Wiki、Slackのガイドを維持し、Markdown文書の構造・リンク・コード例・表・図表の扱いを追加します。文書内のMermaid図も、内容を説明する図表として扱います。Markdownだけに限定せず、文章作成だけに対象を絞ることで、アプリケーションコードを書くskillとの発動範囲を区別します。

### 共通原則と言語固有の指針を分ける

読者と目的、情報源、意味保持、構成の原則は言語に依存しないものとして扱います。日本語の文構造、文体、表記、翻訳時の用語・固有名詞の判断基準は `references/languages/japanese.md` に分け、他言語へ誤適用しないようにします。初版で言語別ガイドを網羅することは求めません。

### 報告の目的に応じて構成を選ぶ

障害速報は現時点の状況把握、事後の障害レポートは影響と対応経緯の振り返りや再発防止に使います。根拠とタスクの扱いは共通の指針にまとめます。障害速報は短い本文を基本とし、事後の障害レポートの時系列は表で示します。媒体固有の書式は必要に応じてWikiやSlackなどのガイドで補います。新しい対応方針の検討や、作業順・依存関係の決定を依頼された場合は `task-planning` と組み合わせます。

### チケットとWikiで進捗を示す

チケット本文には現時点の目的、対象範囲、完了条件を示します。コメントには進捗、判断の経緯、完了時の検証結果を記録します。Jiraなど掲載先のテンプレートや用語に合わせて文面を作ります。状態、担当、期限に専用欄がある場合は、確認できた値を参照します。要件の具体化やタスクの分解も依頼された場合は `task-planning` と組み合わせます。

チケット内の作業一覧では、各項目の完了をチェックボックスで示します。Wikiなどの共有文書では、状態ラベル付きの表で複数タスクの進捗と次の対応を示します。元のチケットがある場合は、確認した時点の状態を載せ、元のチケットへのリンクを添えます。

### Wikiは節の役割を決めてから文を整える

読者が答えを探す順に構成を決めます。編集では、現稿の各節が実際に答えている問いを並べ、節をまたぐ重複や前提の後出しを見つけます。見出しを変更・統合する場合は、既存の節リンクが意図した箇所を指すか確認します。説明を削るときは、読者の判断に必要な条件や、該当箇所から読み始める読者に必要な注意を残します。部分修正でも、参照できる最終稿を通読してページ全体の整合を確認し、編集は依頼範囲で行います。

### 文書の固有規約を優先する

Markdownでも、ADR、変更履歴、skill manifest、エージェント指示、ライセンスなどは固有の形式や外部規約を持つ場合があります。一般的な文体・書式ルールで上書きせず、依頼された文章部分を文書の役割を保って扱います。READMEの節順、Mermaid、バッジ、パスのリンク化などを全プロジェクトに機械的に要求しません。

### 根拠のない情報を加えない

新規作成・編集とも、素材または確認済みの情報源を根拠にします。技術文書は実装・設定・仕様と照合し、既存文書の記述をそのまま事実として引き継ぎません。未確認の情報は本文で断定せず、必要に応じて確認事項または前提として分けます。

推敲、文面の調整、翻訳では、原文の主張、比重、確信度、文の働きを保ちます。内容の更新や事実の訂正を依頼された場合は、確認済みの根拠に沿って依頼範囲の記述を更新し、変更点を示します。要約で情報を選ぶ際は、残す主張の確信度と発言者を保ち、判断に関わる条件や例外を引き継ぎます。

## 参考資料と採用内容

参照元全体は [`agents/_scrapes/`](../../_scrapes/README.md) に取得・lockしています。外部skillは実行時依存ではなく、内容をこのリポジトリの用途へ再構成しています。

| 参考資料 | リビジョン | 参照箇所 | 採用した内容 |
| --- | --- | --- | --- |
| [`khasky/awesome-agent-skills`](https://github.com/khasky/awesome-agent-skills/tree/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7)<br>[調査ノート](../../_scrapes/_repo_notes/khasky_awesome-agent-skills/README.md) | `58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7` | `skills/awesome-code-docs/SKILL.md`、`references/source-and-graph.md`、`references/doc-set.md` | 技術文書の主張を実装・設定などの根拠へ結び付けること、既存文書とコードの食い違いを確認すること。依存グラフに沿った一式生成、網羅的API資料、専用出力階層は初版には採用しない。 |
| [`Lukk17/agent-standards`](https://github.com/Lukk17/agent-standards/tree/fa85e2536eaea4c76eac54ce4e63bd47ba70bf34)<br>[調査ノート](../../_scrapes/_repo_notes/lukk17_agent-standards/README.md) | `fa85e2536eaea4c76eac54ce4e63bd47ba70bf34` | `.agents/skills/markdown-writer/SKILL.md`、`references/readme-and-voice.md`、`references/formatting-rules.md`、`references/multilingual.md` | Markdownが人向けか機械向けかを見分けること、事実をリポジトリから確認すること、リンク・アンカー・翻訳の対応を点検すること。固定の節順、禁止ダッシュ、常時の図表・バッジ・文書マップは採用しない。 |
| [`mitch-avis/agent-skills`](https://github.com/mitch-avis/agent-skills/tree/ce7b8d00d2825ce4044ddf020c3bbe9bb10a662a/mermaid)<br>[調査ノート](../../_scrapes/_repo_notes/mitch-avis_agent-skills/README.md) | `ce7b8d00d2825ce4044ddf020c3bbe9bb10a662a` | `mermaid/SKILL.md`、`mermaid/references/` | 図種の選び分け、Flowchart・Sequence・ER・Class・State・C4などの構文例、よくある構文エラー、レンダラー上での確認を採用。レンダリングスクリプト、依存関係、テーマの詳細、環境固有の強い制限は持ち込まない。記法の正確性は公式Mermaidドキュメントを参照する。 |
| [`nanaism/yomiyasu`](https://github.com/nanaism/yomiyasu)<br>[調査ノート](../../_scrapes/_repo_notes/nanaism_yomiyasu/README.md) | `b14ee43c9b722cf4fd2bb1e893c6c386f1a362aa` | ローカルスナップショットの `SKILL.md`、参照資料 | 主張・比重・確信度・文の働きの保持、主述関係の明確化、情報の不増補。 |
| [`coji/natural-japanese`](https://github.com/coji/natural-japanese)<br>[調査ノート](../../_scrapes/_repo_notes/coji_natural-japanese/README.md) | `03bc944a0c4a9f0b2a66eab065b30de5c529bf08` | `skills/natural-japanese/SKILL.md` | 素材にない事実や意見を足さないこと、読者と目的を先に定めること。 |
| [`seb1n/awesome-ai-agent-skills`](https://github.com/seb1n/awesome-ai-agent-skills)<br>[調査ノート](../../_scrapes/_repo_notes/seb1n_awesome-ai-agent-skills/README.md) | `75865a5d037a4cdaa7f409a4ec14ab9b0292920b` | `writing-and-content/technical-writing/SKILL.md` | 文書種別、読者、素材、構成、ナビゲーション、正確性を確認する流れ。 |
| [`riekelt/technical-writer`](https://github.com/riekelt/technical-writer)<br>[調査ノート](../../_scrapes/_repo_notes/riekelt_technical-writer/README.md) | `85e53729dd959a2795d593d6769068e342cf3486` | `plugins/technical-writer/skills/technical-writing/SKILL.md` | 文書種別・読者・目的・対象外の整理、情報源の確認、形式別指針の分離。 |
| [`callstackincubator/agent-skills`](https://github.com/callstackincubator/agent-skills/blob/59e9d17446a248b21d86f078fcd0bd2d36db1ca4/skills/writing-user-docs/SKILL.md)<br>[調査ノート](../../_scrapes/_repo_notes/callstackincubator_agent-skills/README.md) | `59e9d17446a248b21d86f078fcd0bd2d36db1ca4` | `skills/writing-user-docs/SKILL.md` の Scope、Structure | 読者の判断への影響で情報を選ぶこと、目的に沿った見出し、操作前の前提提示。 |
| [`anthropics/skills`](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/doc-coauthoring/SKILL.md)<br>[調査ノート](../../_scrapes/_repo_notes/anthropics_skills/README.md) | `719bc4d770751e89b8937629f83a2f87bcdef070` | `skills/doc-coauthoring/SKILL.md` の Near Completion、Reader Testing | 完成稿を通読して節間の重複と矛盾を確認し、会話を知らない読者の問いに答えられるか確かめること。 |

既存原稿の各節の役割から構成を見直す手順には、Purdue OWLの [Reverse Outlining](https://owl.purdue.edu/owl/general_writing/the_writing_process/reverse_outlining.html) を参考にしました（2026-12-24確認）。

## 構成

| パス | 役割 |
| --- | --- |
| [SKILL.md](./SKILL.md) | 発動条件、共通手順、出力方針 |
| [README.md](./README.md) | 利用者向け概要、Index、利用例 |
| [references/](./references/README.md) | 共通原則、形式別・言語別ガイド、最終確認 |
| [references/formats/](./references/formats/README.md) | 技術、プロダクト、障害速報・事後報告、チケット、Wiki、Slack、Markdownの形式別方針 |
| [references/diagrams/](./references/diagrams/README.md) | Mermaid図の種類、構文、作成・確認手順 |
| [references/languages/](./references/languages/README.md) | 言語固有の注意点 |

## 保守方針

- 発動条件、共通手順、出力契約を変更した場合は `README.md` とこの `SPEC.md` を同期する。
- 形式別の方針を変更した場合は、該当資料、`references/formats/README.md`、この `SPEC.md` を確認する。
- 言語別資料を追加・変更した場合は、`references/languages/README.md` とこの `SPEC.md` の適用範囲を確認する。
- 外部資料を追加・更新した場合は、取得元リポジトリ全体、URL、参照コミット、調査ノート、参照箇所、採用内容を記録する。既存の無関係なlockは更新しない。
- Markdown方針を追加するときは、一般的な書式の好みを強制規則にせず、対象ホスト、プロジェクト慣例、読者の用途、誤検出を考慮する。
- Mermaidの図種・構文情報はバージョンとレンダラーで差が出るため、外部skillの記述を唯一の仕様とせず、公式資料と対象環境で確認する。
