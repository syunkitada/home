# TylerAkins/ai-agent-skills 調査ノート

`task-planning` が作る計画で、要件、依存関係、検証を実行者がたどれるようにするため、`agent-planning` を調べました。

| 項目 | 内容 |
| --- | --- |
| 調査日 | 2026-12-24 |
| 取得元 | [TylerAkins/ai-agent-skills](https://github.com/TylerAkins/ai-agent-skills) |
| 対象コミット | `8e30a0ab925608d2e84268a5be33d965722837f6` |
| 参照したファイル | [`skills/agent-planning/SKILL.md`](https://github.com/TylerAkins/ai-agent-skills/blob/8e30a0ab925608d2e84268a5be33d965722837f6/skills/agent-planning/SKILL.md) |

## 採用した内容

- 依存関係には、先行タスク名に加え、後続タスクが使う API、形式、成立条件などを示します。ユーザー判断が必要な事項にも、判断を待つタスクを対応づけます。
- 元の要件、作業、検証を照合し、検証で観測する結果を明記します。調査中に確認した内容と、実装後に確かめる内容には、それぞれの時点を示します。
- 実装まで依頼されている場合の引き渡しには、ローカルの `implementation` と関連する skill を使います。

採用先は [task-planning の設計根拠](../../../_skills/task-planning/SPEC.md#外部参考資料) です。

## 未確認事項

上流の Cursor 向け計画機能、`implement-plan` による実装、独立レビューの実行結果は未検証です。
