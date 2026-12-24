# EveryInc/compound-engineering-plugin 調査ノート

`task-planning` の出力の詳しさと、既存計画の見直し方を検討するために `ce-plan` を調べました。

| 項目 | 内容 |
| --- | --- |
| 調査日 | 2026-12-24 |
| 取得元 | [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) |
| 対象コミット | `1d2fa0359d54fa43430476b8b444ca40ba6b341a` |
| 参照したファイル | [`skills/ce-plan/SKILL.md`](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-plan/SKILL.md)、[`references/resume.md`](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-plan/references/resume.md)、[`references/structure.md`](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-plan/references/structure.md) |

## 採用した内容

- `SKILL.md` と `structure.md` を参考に、小さく明確な依頼は短くまとめ、リスクの高い作業や引き渡しのある作業では判断・チェックポイントを詳しくしました。文書保存は依頼を受けた場合に行う既存の方針を適用しました。
- `resume.md` を参考に、既存計画で有効な部分を残し、再検討が必要な箇所とその依存先を更新する手順を設けました。完了の記録は差分や検証結果に照らして扱います。

採用先は [task-planning の設計根拠](../../../_skills/task-planning/SPEC.md#外部参考資料) です。ローカルの計画文書と既存 skill の手順で完結します。

## 未確認事項

確認範囲は記載したファイルの関連箇所です。上流プラグインの起動、対話メニュー、HTML 出力、外部サービスとの連携は未検証です。
