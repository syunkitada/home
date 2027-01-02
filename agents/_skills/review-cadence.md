# Skill 定期見直し台帳

全 skill を対象に、使い続けられる状態を保ちながら出典・手順・データを定期的に見直します。古さは利用停止条件ではありません。見直し期限を過ぎた対象も利用を続け、確認が必要なものとして優先度を上げます。

共通方針は [`AGENTS.md`](./AGENTS.md#定期見直し)、レビュー時の指摘基準は [`review/SKILL.md`](./review/SKILL.md) と [`review/SPEC.md`](./review/SPEC.md) を参照してください。

## 周期

- 全 skill を6か月程度で一巡することを目標に、ローリング方式で確認します。作業量や変更状況で目安を過ぎても利用停止にはせず、次の確認順を調整します。
- 外部データ、CLI / API、頻繁に変わる技術仕様を扱う skill は、3か月ごとを目安に確認します。
- 上流の大きな変更、利用時の誤り・見逃し、ユーザーからの修正があった場合は、次の定期日を待たず関係する箇所を確認します。
- 目安の日を過ぎても skill の利用を止めません。期限超過は見直し候補として記録します。
- 期限超過中の記録がある場合は通常周期の次回日まで待たせず、近い優先確認日を台帳に置きます。優先確認後の通常周期は、見直しが実際に完了した日から起算します。

## 対象と次回目安

日付は `Asia/Tokyo` で管理します。次回目安は初回計画に対する現在の予定日です。実際に見直しを完了した対象は、その完了日から通常周期を設定し直します。

| Skill | 周期 | 次回目安 | 主な確認対象 |
| --- | --- | --- | --- |
| [`ui-ux-design`](./ui-ux-design/README.md) | 3か月 | 2027-04-02 | 2027-01-02に期限超過31件を優先確認。残る経験則の根拠とローカル補正を再確認 |
| [`task-context`](./task-context/README.md) | 3か月 | 2027-04-02 | Codex連携、App Server API、保存形式、状態遷移 |
| [`herdr-workflow`](./herdr-workflow/README.md) | 3か月 | 2027-04-02 | Herdr CLI、remote接続経路、paneとagentの操作手順 |
| [`review`](./review/README.md) | 3か月 | 2027-04-02 | 対象選択、証拠基準、現行のレビュー資料との整合 |
| [`grilling`](./grilling/README.md) | 6か月 | 2027-07-02 | 発動条件、質問と合意、後続skillへの引き渡し |
| [`task-planning`](./task-planning/README.md) | 6か月 | 2027-07-02 | 計画の粒度、受け入れ条件、検証と依存関係 |
| [`implementation`](./implementation/README.md) | 6か月 | 2027-07-02 | 実装手順、必須確認、完了報告と他skillの境界 |
| [`tdd`](./tdd/README.md) | 6か月 | 2027-07-02 | RED / GREEN / REFACTOR、テスト範囲、失敗時の扱い |
| [`verification`](./verification/README.md) | 6か月 | 2027-07-02 | 完了条件、検証方法、証拠と未確認事項 |
| [`git-workflow`](./git-workflow/README.md) | 6か月 | 2027-07-02 | Git操作、履歴・外部状態の境界、リポジトリ規約との整合 |
| [`prose-writing`](./prose-writing/README.md) | 6か月 | 2027-07-02 | 文書形式、言語別資料、外部仕様や書式の参照 |
| [`session-retrospective`](./session-retrospective/README.md) | 6か月 | 2027-07-02 | 証拠の扱い、分類、提案と変更の境界 |

## 見直し手順

1. 対象の `SKILL.md`、`SPEC.md`、README、ローカル実装・データを照合します。
2. 外部依存がある場合はSPECに記録したURLと固定リビジョンを基準にし、必要な現行仕様や上流差分を確認します。取得できない情報は未確認として残します。
3. 例、コマンド、パス、リンク、索引、出典が対象の実際の使い方と合うか確認します。
4. 確認結果を「現行」「見直し候補（利用可）」「修正が必要」「確認できず」に分けます。古さだけの場合は「見直し候補（利用可）」です。
5. `verifiedAt` や確認日を更新する場合は、該当する内容を実際に再確認し、根拠も記録します。日付だけを進めません。
6. 修正が必要な場合は、具体的な不一致と影響を示し、関係するSPEC、README、索引を同じ変更で同期します。
7. 完了した見直しを下の記録へ追記し、実際の完了日から周期を起算して次回目安を更新します。

## 見直し記録

| 日付 | 対象 | 確認範囲 | 結果・次の対応 |
| --- | --- | --- | --- |
| 2027-01-02 | 全12 skill | README / SKILL / SPEC の入口ファイル、台帳coverage、README Index、変更文書のローカルリンク、task-contextの完了契約とreviewの鮮度基準。外部仕様と大規模データ全件は未確認 | 構成と主要な運用方針の初回ベースライン。各skillの詳細な出典・手順・データ確認は周期に沿って実施 |
| 2027-01-02 | ui-ux-design | `data-provenance.json` の `needs-reviewDays` と `needs-review` 記録の日付、台帳の初回確認日を照合。データの内容・出典の現行性は未確認 | 90日目安を超えた記録が31件（確認から143日、目安より53日超過）。優先確認を2027-01-16に前倒し。古さだけでデータを利用停止にしない。実確認後に3か月周期へ戻す |
| 2027-01-02 | ui-ux-design | `ui-reasoning.csv` の期限超過31件、`products.csv` / `colors.csv` の派生参照、検索・スタイル選択経路、固定上流 `c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6` と現行 main [`4904191fb2b6a56c90d6b8cd10c50462a578dd29`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/4904191fb2b6a56c90d6b8cd10c50462a578dd29) の差分 | 31/31件で参照先とカテゴリ対応を確認。validator成功。Telemedicineのスタイル順が実行時に Neumorphism を選び、styles.csv のアクセシビリティリスク記載と衝突するため、products / reasoning の両行を Accessible & Ethical 優先に補正し、SPECに差分を記録。Crowdfunding等の経験則は外部根拠がなく未確認のまま利用可。上流由来の `verifiedAt` は書き換えず、ローカル見直し日をこの台帳で管理。次回は2027-04-02 |
