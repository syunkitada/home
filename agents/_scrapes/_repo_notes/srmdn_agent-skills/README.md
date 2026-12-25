# srmdn/agent-skills 調査ノート

再開時に古いAIコンテキストをそのまま信頼せず、現在の作業状態へ照合する方法を検討するため、`handoff` skill を調べました。

| 項目 | 内容 |
| --- | --- |
| 調査日 | 2026-12-25 |
| 取得元 | [srmdn/agent-skills](https://github.com/srmdn/agent-skills) |
| 対象コミット | `c6ba8f782844c95352f8b5350e39456de252107a` |
| 参照したファイル | [`skills/handoff/SKILL.md`](https://github.com/srmdn/agent-skills/blob/c6ba8f782844c95352f8b5350e39456de252107a/skills/handoff/SKILL.md) |

## 採用した内容

- 既存チェックポイントを読み、記録の主張を現在のリポジトリ・成果物・検証結果に照合してから再開する考え方を採用します。
- 会話由来の要望・仮定と、ツールやファイルで確認した事実を分け、次の一手を具体的に記録します。
- 作業状態が食い違う場合は、根拠なしに完了や進捗を推測しません。

採用先は [`task-context` の設計根拠](../../../_skills/task-context/SPEC.md#外部参考資料) です。`HANDOFF.md` への固定、チェックポイント作成後に作業を停止する動作は採用せず、ユーザー指定の `context.md` と継続作業の再開に合わせます。

## 未確認事項

確認範囲は `skills/handoff/SKILL.md` です。付属する外部ツールや、別ホストでの手順は調査していません。
