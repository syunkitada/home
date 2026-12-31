# anthropics/skills 調査ノート

| 項目 | 内容 |
| --- | --- |
| 取得元 | [anthropics/skills](https://github.com/anthropics/skills) |
| 調査日 | 2026-12-31 |
| 対象コミット | `719bc4d770751e89b8937629f83a2f87bcdef070` |
| 参照ファイル | [doc-coauthoring/SKILL.md](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/doc-coauthoring/SKILL.md) の Near Completion と Reader Testing、[frontend-design/SKILL.md](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/SKILL.md) の題材設定、デザイン計画、自己批評、画面文言、および [frontend-design/LICENSE.txt](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/LICENSE.txt) の Apache 2.0 条件 |

## 採用内容

完成稿を通読して節をまたぐ流れや重複を確認する方法と、編集時の会話を知らない読者が主要な問いに答えられるか確かめる方法を [出力前の確認](../../../_skills/prose-writing/references/review.md) に反映しました。実行時は、本文と必要な参照先をたどる自己点検として行います。

`frontend-design/SKILL.md` からは、題材・利用者・目的を起点にした短いデザイン計画、実装前に依頼へ照らして計画を批評する流れ、装飾を抑えて視線の中心を定める考え方、利用者目線の画面文言を採用しました。これらを [ローカル UI/UX Design skill の `SKILL.md`](../../../_skills/ui-ux-design/SKILL.md) に改変して統合しました。よくある見た目の例は、禁止規則ではなく「題材固有の理由があるか」を調べる材料として扱います。Apache 2.0 の条件はローカルの [`LICENSE-ANTHROPIC-APACHE-2.0.txt`](../../../_skills/ui-ux-design/licenses/LICENSE-ANTHROPIC-APACHE-2.0.txt) にコピーし、改変したファイルに出典通知を置きました。

## 未確認事項

上流スキルの共同執筆手順や、別のエージェントによる読者テストの実行結果は未確認です。`frontend-design` の指針を適用した実画面での効果も、具体的な生成結果を使っては評価していません。
