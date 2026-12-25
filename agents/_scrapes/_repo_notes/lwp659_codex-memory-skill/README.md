# lwp659/codex-memory-skill 調査ノート

タスク単位のAIコンテキストを保存し、中断後に再開する skill の形式を検討するため、`memory` skill を調べました。

| 項目 | 内容 |
| --- | --- |
| 調査日 | 2026-12-25 |
| 取得元 | [lwp659/codex-memory-skill](https://github.com/lwp659/codex-memory-skill) |
| 対象コミット | `2a5d6ec068e71fc4fd23043683739d3e58868430` |
| 参照したファイル | [`memory/SKILL.md`](https://github.com/lwp659/codex-memory-skill/blob/2a5d6ec068e71fc4fd23043683739d3e58868430/memory/SKILL.md)、[`README.md`](https://github.com/lwp659/codex-memory-skill/blob/2a5d6ec068e71fc4fd23043683739d3e58868430/README.md)、[`examples/handoff.example.md`](https://github.com/lwp659/codex-memory-skill/blob/2a5d6ec068e71fc4fd23043683739d3e58868430/examples/handoff.example.md) |

## 採用した内容

- タスクの目的、受け入れ条件、決定事項、完了事項、対象ファイル、リスク、再開地点、次の手順を短い最新状態として持つ考え方を採用します。
- 同じタスクのコンテキストファイルを更新し、タスクごとに状態を分離します。人向けの `task.md` とAI向けの `context.md` は、ユーザーの指定に合わせて別ファイルにします。
- 記録には検証済みの作業状態を使い、会話全文や秘密情報を保存しません。

採用先は [`task-context` の設計根拠](../../../_skills/task-context/SPEC.md#外部参考資料) です。

## 未確認事項

確認範囲は記載したファイルです。上流skillの異なるホストでの動作、長期利用時の状態更新品質は検証していません。
