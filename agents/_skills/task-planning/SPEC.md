# タスク計画スキルの契約と設計根拠

このファイルは task-planning skill の適用範囲、計画の契約、出力方針、設計根拠を定義する保守契約です。実行時の詳細手順は [SKILL.md](./SKILL.md) に記載します。

## 適用範囲

対象は、実装前に要件や作業を整理する依頼と、既存計画の見直しです。

- `implementation` で扱うすべての実装依頼と、文書をファイルとして作成・更新する `prose-writing` の依頼。小規模または要件・手順が明確な場合も計画し、計画の詳しさだけを調整します。
- 新機能、修正、リファクタリング、設定変更などを複数の作業へ分解する依頼
- 要件、対象範囲、完了条件、依存関係、実装順序が曖昧な依頼
- 既存の構成、利用経路、テスト、運用制約を調べて実装方針を決める依頼
- 複数の担当者やセッションへ、独立して検証できる単位で作業を引き渡す依頼
- 既存計画の合意や進捗を根拠に、変更された要件や残作業を計画へ反映する依頼

計画だけの依頼では、読み取り専用で調査し、会話で計画を提示します。実装依頼では task-context で記録を開始・再開してから必ず計画を作成し、成果物に応じて implementation またはファイルに保存する文書を扱う prose-writing に引き渡します。計画後は判断を妨げる未決事項がなければ作業を続けます。計画文書やタスク一覧の保存を依頼された場合は、指定されたファイルを作成・更新し、最初の変更前に task-context の記録を用意します。

## 計画の契約

- ユーザーの目的、制約、対象範囲、成果物を押さえ、適用される規約、仕様、利用経路、テスト、運用手順のうち計画の判断に必要な箇所を確認する。
- 確認済みの事実には根拠を、実装中に確かめられる仮定には見直し条件を添える。ユーザー判断が必要な事項は、影響と判断に依存する作業を示して尋ねる。
- 受け入れ条件を観測可能な結果で定義し、必要に応じてエラー、境界値、互換性、移行、ロールバックを含める。
- 検証可能な垂直スライスを優先し、各タスクの成果物、受け入れ条件、検証方法と期待結果を示す。後続が使う契約、対象パス、チェックポイントは実行判断に必要な箇所に付ける。
- 最新の依頼と有効な仕様・合意を作業と検証に照らし、漏れ、共有契約の矛盾、未確認のパスやコマンドを確認する。調査結果と実装後の検証予定は明記する。
- 小さく範囲が明確な計画は簡潔にまとめる。リスク、依存関係、引き渡しに応じて根拠や判断を詳しくする。
- 既存計画の更新では、合意と完了の記録を履歴として保ち、現在の受け入れ条件を満たす根拠が不足する作業を残作業または再確認事項に含める。
- 保存先の指定に従い、選択を任された新規計画は既存文書と重ならない場所に保存する。指定先に別作業の計画があり、その置き換えを依頼されていない場合は、文書を保持して代替の保存先を確認する。
- 実装まで依頼されている場合は、作成した計画と参照した要件を引き渡し、依頼済みの範囲で作業を進める。判断待ちの項目は、依存する作業の着手条件とする。

## 対象外

- 差分や成果物の評価だけを求められた依頼
- 計画作成を理由にしたプロダクトの実装、Git の変更操作、外部トラッカー操作

## 参考資料と採用内容

この skill の設計根拠として、外部skillの内容を照合し、リポジトリ内の既存skill・規約へ調整しています。参考リポジトリは実行時依存ではありません。

### 外部参考資料

| 参考資料 | リビジョン | 参照したパス | 取り入れた内容と調整 |
| --- | --- | --- | --- |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/dc27a9c2e13721158157632de61b4106c6c2a2a1)<br>[調査ノート](../../_scrapes/_repo_notes/addyosmani_agent-skills/README.md) | `dc27a9c2e13721158157632de61b4106c6c2a2a1` | `skills/planning-and-task-breakdown/SKILL.md` | 読み取り専用の計画、依存順序、垂直スライス、タスクごとの受け入れ条件・検証、チェックポイント、未完了計画の上書き防止を採用。標準の `tasks/` への保存は、ユーザーの明示依頼がある場合に限定 |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/c55ee46073ed923f86ce59a5eb3b6d895095d1b7)<br>[調査ノート](../../_scrapes/_repo_notes/mattpocock_skills/README.md) | `c55ee46073ed923f86ce59a5eb3b6d895095d1b7` | `skills/engineering/to-tickets/SKILL.md` | tracer-bullet型の垂直スライス、ブロッキング関係、広範囲リファクタリングの expand–contract を採用。外部トラッカーへの公開と承認フローは、このskillの計画境界から分離 |
| [obra/superpowers](https://github.com/obra/superpowers/tree/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills)<br>[調査ノート](../../_scrapes/_repo_notes/obra_superpowers/README.md) | `5bf4e78011075bcfc0dc295f0724994cd123ee71` | `skills/writing-plans/SKILL.md` | 実装方針、対象ファイル、テスト、粒度、プレースホルダー検査、計画のセルフレビューを採用。頻繁なcommitや特定の実行サブスキルの強制は、ローカルの `git-workflow` と明示依頼の方針に合わせて採用しない |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-plan/SKILL.md)<br>[調査ノート](../../_scrapes/_repo_notes/EveryInc_compound-engineering-plugin/README.md) | `1d2fa0359d54fa43430476b8b444ca40ba6b341a` | `skills/ce-plan/SKILL.md`、`skills/ce-plan/references/resume.md`、`skills/ce-plan/references/structure.md` | リスクや引き渡しに合った計画の詳しさと、既存計画の有効な箇所を保つ更新手順を採用。文書の保存と実装への移行は、この skill の依頼範囲に従う |
| [TylerAkins/ai-agent-skills](https://github.com/TylerAkins/ai-agent-skills/blob/8e30a0ab925608d2e84268a5be33d965722837f6/skills/agent-planning/SKILL.md)<br>[調査ノート](../../_scrapes/_repo_notes/TylerAkins_ai-agent-skills/README.md) | `8e30a0ab925608d2e84268a5be33d965722837f6` | `skills/agent-planning/SKILL.md` | タスク間で受け渡す契約、要件と検証の照合、判断待ちの影響範囲を明示する手順を採用。引き渡し先には、このリポジトリの既存 skill を使う |

### リポジトリ内の参考資料

| 参考資料 | 参照した内容 | 採用した内容 |
| --- | --- | --- |
| [リポジトリガイドライン](../../../AGENTS.md) | READMEの役割、相対リンク、構成変更時の同期 | READMEとSPECを入口から参照できる構成にし、構成変更時の同期を計画の確認対象に含める |
| [skill directory guidelines](../AGENTS.md) | README、SKILL、SPECの役割と参考資料の管理 | 実行手順をSKILL、契約と出典をSPECへ分離する |
| [implementation/SKILL.md](../implementation/SKILL.md) | 計画と実装の責務分離、受け入れ条件、実装単位 | 計画から実装へ引き渡す条件と、実装時に同期すべき構成説明を計画へ含める |
| [prose-writing/SKILL.md](../prose-writing/SKILL.md) | ファイルに保存する人向け文書の作成・編集 | 保存文書の作成・更新は計画後に prose-writing へ引き渡し、会話だけで文章を返す依頼とは区別する |
| [tdd/SKILL.md](../tdd/SKILL.md) | RED、GREEN、REFACTORとテスト方針 | 挙動変更の各タスクに、必要なテスト設計と検証方法を持たせる |
| [verification/SKILL.md](../verification/SKILL.md) | 要件、検証結果、差分、未確認事項の確認 | 各タスクとチェックポイントに、検証対象と未確認事項を記録する |
| [git-workflow/SKILL.md](../git-workflow/SKILL.md) | Git履歴・外部操作の明示依頼と安全な扱い | 計画作成とcommit、push、PRなどを分離する |

この一覧は内容を照合して整理した設計根拠です。`task-planning` の初出コミット `f3b9a25` に、これらの出典が明示的に記録されていたことを示すものではありません。

## 維持・改善

`SKILL.md` の発動条件、計画手順、タスク形式、出力境界を変更した場合は、この SPEC と README を同じ変更で更新します。計画漏れ、依存順序の誤り、受け入れ条件や検証不足、未完了計画の上書きリスクが見つかった場合は、発生条件と対応方針を追記します。
