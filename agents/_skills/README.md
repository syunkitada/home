# 自分用スキル

自分の作業に合わせて作成・カスタマイズしたスキルの正本を管理します。使い方は各スキルの README を参照してください。保守契約や参考資料を分離している skill では、README からリンクされた SPEC.md を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`AGENTS.md`](./AGENTS.md) | 配下の skill に共通する文書構成、参考資料、構成変更の管理ルール |
| [`grilling/`](./grilling/README.md) | 計画、設計、意思決定を質問ラウンドで掘り下げ、実装前の共通理解を作る skill |
| [`task-planning/`](./task-planning/README.md) | すべての実装前に計画し、作業を受け入れ条件と検証方法へ整理する skill |
| [`task-context/`](./task-context/README.md) | 実装開始前にタスク記録を開始・再開し、task-planning を必ず経由して作業状態と再開情報を保持する skill |
| [`ui-ux-design/`](./ui-ux-design/README.md) | UI/UX の検索可能な設計ガイドとデザイン計画・自己批評の手順を提供する skill |
| [`implementation/`](./implementation/README.md) | 仕様に基づいてコード、設定、ドキュメントを変更する skill |
| [`tdd/`](./tdd/README.md) | 挙動変更やバグ修正をテスト駆動で進める skill |
| [`verification/`](./verification/README.md) | 完了前に要件、検証結果、差分を確認する skill |
| [`review/`](./review/README.md) | コード・設定・文書の変更や成果物を、仕様と根拠に基づいて評価する skill。必要に応じてセキュリティも確認する |
| [`review-cadence.md`](./review-cadence.md) | 全 skill の定期見直し周期、優先対象、確認記録を管理する台帳 |
| [`git-workflow/`](./git-workflow/README.md) | ブランチ、コミット、PR、競合解消などの Git 操作を安全に進める skill |
| [`herdr-workflow/`](./herdr-workflow/README.md) | SSH / remote 作業、必要な場合の local Herdr pane、中断後の再開を扱う skill |
| [`prose-writing/`](./prose-writing/README.md) | MarkdownやMermaid図、技術・プロダクト説明、障害速報・事後報告、チケット、Wiki、Slackなど、人が読む文章を多言語で作成・編集する skill |
| [`session-retrospective/`](./session-retrospective/README.md) | セッションを振り返り、skill・設定・文書・ツール利用の改善候補を提案する skill |

## 配置方針

各スキルをこのディレクトリの `<skill-name>/` から `~/.agents/skills/<skill-name>` へ個別にシンボリックリンクします。リポジトリルートで次を実行します。

```bash
./agents/setup.sh skills
```

同じ正本へのリンクがあれば変更せず、同名の通常ファイル・ディレクトリ・別のリンク・リンク切れがあれば、選択した全対象の事前確認で上書きせずに停止します。参照元は `AGENT_SKILLS_SOURCE_DIR`、配置先は `AGENT_SKILLS_HOME` で変更できます。

スキル名を変更・廃止した場合、既存の旧名リンクは自動移行・削除しません。旧リンクが不要になったこととリンク先を確認し、不要なリンクだけを手動で削除してから `./agents/setup.sh skills` を再実行してください。文章作成・編集には `prose-writing` を使用します。旧名の `japanese-writing`、`japanese-writing-polish`、`writing` のリンクは自動移行しません。

`$code-review` と `$security-review` の呼び出しは `$review` に移行してください。セキュリティに絞るときは `$review この認証変更をセキュリティレビューしてください` のように観点を指定します。

各直下ディレクトリには `SKILL.md` が必要です。参考として取得した外部スキルは [`../_scrapes/`](../_scrapes/README.md) に分離し、ここへ自動配置しません。

全 skill は定期的に見直します。古さは利用停止条件ではなく、見直しの優先度を上げる信号です。周期と記録は [`review-cadence.md`](./review-cadence.md) を参照してください。

## 開発ライフサイクル

ファイルや保存成果物の作成・更新・移動・削除を伴う実装依頼では、作業開始時に `task-context` の記録を開始・再開し、規模や要件の明確さにかかわらず `task-planning` で計画してから成果物に応じた作業スキルへ進みます。コード、設定、構成説明、目次、Index、相対リンクの変更は `implementation`、人向け文書の本文をファイルに作成・編集する場合は `prose-writing` で扱います。小さな作業では計画を短くします。`grilling` は設計の前提をユーザーと掘り下げる場合に使います。挙動変更では計画後に `tdd`、完了前には `verification`、差分や成果物を評価する依頼には `review` を使います。コミット、PR、競合解消などの Git 操作は `git-workflow` に分けます。

`grilling` は成果物の作成・更新を伴う場合に、質問から合意までをタスク記録に残します。計画だけを会話で提示する依頼では新しい記録を作りません。すべての実装作業では、`task-context` で記録を開始・再開してから `task-planning` を適用し、その後に成果物を扱うスキルへ引き渡します。`review` と `verification` は既存の対象作業の記録に結果を残します。`session-retrospective` は振り返りに、`git-workflow` はコミットやPRの文面作成に既存の記録を参照します。 [他のスキルと組み合わせる](./task-context/README.md#他のスキルと組み合わせる)

`herdr-workflow` は中断や引き継ぎ後の再開に役立つ場合に、既存の `context.md` を使います。

外部資料を根拠にした API 調査や知識整理が増えた場合は、`research` または `source-research` を追加候補とします。実装の責務と重複する `planning-and-task-breakdown`、`incremental-implementation`、`verification-before-completion` は既存 skill に統合します。一般的なデバッグ手順は独立 skill とせず、エージェントの判断で進めます。
