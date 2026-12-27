# prose-writing

人が読む文章・文書の作成、編集、翻訳、要約、推敲に使う skill です。日本語を含む複数の言語に対応し、Markdown文書や文書内のMermaid図、技術・プロダクト説明、障害速報、事後の障害レポート、チケット本文・コメント、Wiki、Slack投稿を扱います。アプリケーションコードや設定の作成は対象外です。

実行入口は [SKILL.md](./SKILL.md)、設計根拠と保守契約は [SPEC.md](./SPEC.md) です。

文書をファイルとして作成・更新する依頼は、規模や要件の明確さにかかわらず task-context で記録を開始・再開し、task-planning で計画してから prose-writing で編集します。小さな作業では計画を短くします。会話上で文章を作るだけの場合は計画を作りません。 [task-context](../task-context/README.md) · [task-planning](../task-planning/README.md)

## Index

| パス | 役割 |
| --- | --- |
| [SKILL.md](./SKILL.md) | 発動条件、共通手順、出力方針 |
| [SPEC.md](./SPEC.md) | 適用範囲、設計判断、参考資料、保守方針 |
| [references/](./references/README.md) | 共通原則、形式別・言語別ガイド、最終確認 |

## 利用例

~~~text
$prose-writing write technical READMEの概要を素材に基づいて作成して
$prose-writing edit slack この依頼文を相手が判断しやすい形に整えて
$prose-writing translate markdown このREADMEを英語に翻訳して
$prose-writing summarize wiki この議事録を決定事項と未決事項が分かるように要約して
$prose-writing polish Markdownの見出しとリンクを確認しながら文章を推敲して
$prose-writing mermaid この処理フローを文書に載せる図にして
$prose-writing write incident-notice 現在の影響と対応状況をSlack向けの速報にして
$prose-writing write incident-report この障害の記録から、時系列、一次対応、恒久対応とタスクをまとめて
$prose-writing write ticket この要件から、Jiraのタスクのタイトル、本文、作業チェックリストを書いて
$prose-writing write ticket この作業メモから、進んだことと次に確認することをチケットのコメントにまとめて
$prose-writing write wiki このタスク一覧を、状態ラベルと次の対応が分かる進捗表にして
$prose-writing edit wiki 必要な条件を残し、ページ全体の節順と重複を見直して
~~~

タイトルは英語を標準とし、依頼で指定された言語や掲載先の言語規約に従います。本文の言語や形式は、依頼内容、素材、出力先から判断します。事実確認やリポジトリ内の文書変更を伴う場合は、必要に応じて別のskillと組み合わせます。

障害の報告で `report` と指定すると、報告の目的に合わせて障害速報か事後の障害レポートを選びます。[報告形式の選び方と共通原則](./references/formats/report.md)

Wikiでは、読者が答えを探す順に構成を整え、修正後にページ全体の流れを見直します。[Wikiのガイド](./references/formats/wiki.md)

## 保守

共通原則、形式別ガイド、言語別ガイドを変更した場合は、[SKILL.md](./SKILL.md)、該当する [references/](./references/README.md)、[SPEC.md](./SPEC.md) を同期します。外部資料は実行時依存にせず、出典、参照コミット、採用内容を `SPEC.md` に記録します。
