# leanderpaul/ai-skills 調査ノート

タスク単位の文脈分割と、実行中の状態を会話履歴から切り離す方法を検討するため、`project-orchestrator` と関連資料を調べました。

| 項目 | 内容 |
| --- | --- |
| 調査日 | 2026-12-25 |
| 取得元 | [leanderpaul/ai-skills](https://github.com/leanderpaul/ai-skills) |
| 対象コミット | `4dfa1cd5e3b084dea997cecfc8ccfd6938c84c13` |
| 参照したファイル | [`skills/project-orchestrator/SKILL.md`](https://github.com/leanderpaul/ai-skills/blob/4dfa1cd5e3b084dea997cecfc8ccfd6938c84c13/skills/project-orchestrator/SKILL.md)、[`references/state_management.md`](https://github.com/leanderpaul/ai-skills/blob/4dfa1cd5e3b084dea997cecfc8ccfd6938c84c13/skills/project-orchestrator/references/state_management.md)、[`references/task_management.md`](https://github.com/leanderpaul/ai-skills/blob/4dfa1cd5e3b084dea997cecfc8ccfd6938c84c13/skills/project-orchestrator/references/task_management.md) |

## 採用した内容

- タスク一覧・計画と、実行中に引き継ぐ状態を別の情報として扱います。
- 状態ファイルは作業の時系列記録ではなく、現在存在する機能・決定・注意点など、次の作業に必要な事実を短く保つ考え方を採用します。
- タスクや作業の区切りごとに保存状態を読み直すことで、会話記憶のずれや重複作業を抑える考え方を採用します。

採用先は [`task-context` の設計根拠](../../../_skills/task-context/SPEC.md#外部参考資料) です。サブエージェントの必須利用、プロジェクト共通の `ARCHITECTURE.md` / `TASKS.md` / `STATE.md`、追記型の全履歴は採用せず、ユーザーが指定したタスクフォルダと最新状態の `context.md` に絞ります。

## 未確認事項

確認範囲は記載した3ファイルです。外部オーケストレーター、パーサー、ログ出力など、スキル実行以外の機能は検証していません。
