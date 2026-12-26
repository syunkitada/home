# 完了前検証スキルの契約と設計根拠

このファイルは verification skill の適用範囲、証拠基準、検証と報告の契約、設計根拠を定義する保守契約です。実行時の詳細手順は [SKILL.md](./SKILL.md) に記載します。

## 適用範囲

対象は、作業完了、修正完了、テスト成功、要件充足などの主張を、現在の変更状態と新しい確認結果で裏付ける次の依頼です。

- 実装、修正、設定変更、文書・構成変更の完了確認
- テスト、型検査、lint、build、起動確認、リンク・構文・配置確認
- 要件、受け入れ条件、差分、作業ツリー、未確認事項の照合
- レビュー結果や他のエージェントの報告を、独立した証拠で確認する作業

検証だけの依頼では、プロダクトのコード、設定、テスト、生成物を変更しません。失敗の修正、原因究明、レビューそのものは、それぞれ対応する skill へ分けます。

## 検証の契約

- 完了を主張する前に、主張ごとに必要な証拠と検証方法を定義する。
- 現在の変更状態で新しい検証を実行し、過去の結果や変更した事実だけで成功を推測しない。
- `AGENTS.md`、README、仕様、チケット、計画、実装、利用経路から対象範囲と完了条件を固定する。
- `git status` と `git diff` で、ステージ済み、未ステージ、未追跡、生成物、意図しない変更を区別する。
- プロジェクトの標準コマンドを発見し、最も狭い有効な検証から関連経路へ広げる。全体検証は、適用される規約または変更範囲・リスクに応じて選ぶ。
- コマンドの終了コードと出力を読み、確認できた主張、失敗、未確認事項を分ける。
- テスト成功を、未実行経路、要件全体、境界条件の証明として過大解釈しない。
- 文書・構成変更では、リンク、構文、Index、配置、ファイル一覧を検証対象にする。
- 実行できない検証は、理由、代替確認、残るリスクを報告する。
- 失敗を隠すための実装変更、破壊的な環境準備、無関係な外部状態変更を行わない。
- 完了報告には、検証コマンドまたは確認方法、終了コード、出力、対象範囲、未確認事項を含める。
- 対象作業に対応する既存のセッション記録があり、記録の更新が許されている場合は、確認の根拠、結果、未確認事項を `context.md` に反映する。 [task-context](../task-context/SKILL.md#既存のタスク記録に確認結果を残す)

## 対象外

- 検証結果を受けたバグ修正や実装変更。変更は `implementation`、挙動のテスト駆動は `tdd` を使う。
- 原因究明だけを目的とする診断。再現と切り分けを別の依頼として扱う。
- レビューだけを目的とする依頼。差分や成果物の問題評価は `review` を使う。
- 検証を理由にしたcommit、push、branch、PR、merge、release、外部サービスへの更新。
- 現在の変更と関係のない全体テストだけを、完了の根拠にすること。

## 参考資料と採用内容

この skill の設計根拠として、外部skillの内容を照合し、リポジトリ内の既存skill・規約へ調整しています。参考リポジトリは実行時依存ではありません。

### 外部参考資料

| 参考資料 | リビジョン | 参照したパス | 取り入れた内容と調整 |
| --- | --- | --- | --- |
| [obra/superpowers](https://github.com/obra/superpowers/tree/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills)<br>[調査ノート](../../_scrapes/_repo_notes/obra_superpowers/README.md) | `5bf4e78011075bcfc0dc295f0724994cd123ee71` | `skills/verification-before-completion/SKILL.md` | Evidence before claims、主張ごとの検証、完全なコマンド出力と終了コードの確認、古い結果や推測の排除を採用。絶対的な文言はローカルの証拠・未確認事項の報告契約へ調整 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/dc27a9c2e13721158157632de61b4106c6c2a2a1)<br>[調査ノート](../../_scrapes/_repo_notes/addyosmani_agent-skills/README.md) | `dc27a9c2e13721158157632de61b4106c6c2a2a1` | `skills/incremental-implementation/SKILL.md` | 各実装単位でのテスト・検証、作業状態を壊さないこと、最終検証、スコープ規律を採用。広い検証は規約や変更範囲・リスクに応じて選び、各単位のcommitやfeature flagはこの skill の対象外として採用しない |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/c55ee46073ed923f86ce59a5eb3b6d895095d1b7)<br>[調査ノート](../../_scrapes/_repo_notes/mattpocock_skills/README.md) | `c55ee46073ed923f86ce59a5eb3b6d895d1b7` | `skills/engineering/implement/SKILL.md` | 型検査、focused test、全体テストを段階的に確認する考え方を採用。自動commitと自動reviewはローカルの明示依頼ルールに合わせて分離 |

### リポジトリ内の参考資料

| 参考資料 | 参照した内容 | 採用した内容 |
| --- | --- | --- |
| [リポジトリガイドライン](../../../AGENTS.md) | READMEの役割、相対リンク、構成変更時の同期 | 文書・構成変更の検証でREADME、Index、相対リンク、ファイル一覧を確認する |
| [skill directory guidelines](../AGENTS.md) | README、SKILL、SPECの役割と参考資料の管理 | 実行手順をSKILL、契約と出典をSPECへ分離する |
| [implementation/SKILL.md](../implementation/SKILL.md) | 実装単位、受け入れ条件、完了前の差分・未確認事項確認 | 実装後にverificationを独立した完了ゲートとして使う |
| [task-planning/SKILL.md](../task-planning/SKILL.md) | 受け入れ条件、検証方法、未解決事項、チェックポイント | 計画の受け入れ条件と検証方法を照合する |
| [tdd/SKILL.md](../tdd/SKILL.md) | focused test、関連テスト、必要な広い検証、テスト不能時の代替検証 | 挙動変更の検証範囲と未確認経路の報告へ反映する |
| [review/SKILL.md](../review/SKILL.md) | レビュー対象の固定、根拠、再現可能な検証、未確認事項 | レビューと完了検証の責務を分け、必要な場合に組み合わせる |
| [git-workflow/SKILL.md](../git-workflow/SKILL.md) | Git操作と外部状態変更の安全な扱い | 検証からcommit、push、PRなどを分離する |

この一覧は内容を照合して整理した設計根拠です。`verification` の初出コミット `f3b9a25` に、これらの出典が明示的に記録されていたことを示すものではありません。

## 維持・改善

`SKILL.md` の証拠基準、検証手順、対象範囲、報告形式を変更した場合は、この SPEC と README を同じ変更で更新します。誤った完了主張、検証漏れ、過剰な全体テスト、未追跡ファイルの見逃しが見つかった場合は、発生条件と対応方針を追記します。
