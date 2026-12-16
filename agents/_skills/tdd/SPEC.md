# テスト駆動開発スキルの契約と設計根拠

このファイルは tdd skill の適用範囲、RED・GREEN・REFACTORの契約、検証方針、設計根拠を定義する保守契約です。実行時の詳細手順は [SKILL.md](./SKILL.md) に記載します。

## 適用範囲

対象は、テストによって変更の挙動を固定・検証する次の変更です。

- 新しいロジックやAPIの挙動の追加
- バグの再現と修正
- 既存の挙動、境界条件、エラー処理、互換性の変更
- 外部から見える挙動を維持するリファクタリング
- 挙動を変える設定変更の回帰検証

純粋な文書変更、挙動に影響しない静的設定、生成物の更新は対象外です。テストを先に書けない場合は、TDDを黙って省略せず、理由、代替検証、未確認の経路、残るリスクを報告します。

## TDDの契約

- 実装前に、変更する利用者向け挙動を観測可能なテストシナリオへ変換する。
- REDでは、最小のテストまたは再現テストが、期待する理由で失敗することを確認する。
- GREENでは、REDを通す最小限の実装だけを行い、未要求の一般化や無関係な整理を混ぜない。
- REFACTORはGREENを確認した後に行い、各変更の後でテストを再実行する。
- テストは内部実装の呼び出しではなく、結果、状態、出力、エラーなどの外部から観測できる契約を優先する。
- モックは、実装を直接使えない外部サービス、非決定的な依存、制御不能な副作用などに限定する。
- 最も狭いテストから開始し、必要に応じて関連テスト、境界・統合経路、全体テストへ検証範囲を広げる。広い検証は、適用される規約または変更範囲・リスクに応じて選ぶ。
- テストがすぐに通った場合は、既存挙動を誤って再記述していないか、変更前の不具合を捕捉できるか確認する。
- 完了報告では、各サイクルのコマンドと結果、未検証の経路、実行できなかった確認を区別する。
- 実装全体、完了前検証、Git操作は、それぞれ対応する skill と明示的な依頼へ分ける。

## 対象外

- 文書、コメント、リンク、静的設定、生成物だけの変更で、実行時の挙動が変わらないもの
- 計画だけの依頼。計画は `task-planning` を使う
- TDDを理由にした未要求のプロダクト改善、テスト対象外の大規模リファクタリング
- テストを通すための期待値の弱体化、失敗テストの削除、テスト不能理由を隠した完了報告
- TDDの完了を理由にしたcommit、push、PR、merge、releaseなどのGit操作

## 参考資料と採用内容

この skill の設計根拠として、外部skillの内容を照合し、リポジトリ内の既存skill・規約へ調整しています。参考リポジトリは実行時依存ではありません。

### 外部参考資料

| 参考資料 | リビジョン | 参照したパス | 取り入れた内容と調整 |
| --- | --- | --- | --- |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/dc27a9c2e13721158157632de61b4106c6c2a2a1)<br>[調査ノート](../../_scrapes/_repo_notes/addyosmani_agent-skills/README.md) | `dc27a9c2e13721158157632de61b4106c6c2a2a1` | `skills/test-driven-development/SKILL.md` | テスト方法の発見、RED・GREEN・REFACTOR、バグ再現、結果ベースのアサーション、実装に近いテストダブル、単体・統合・E2Eの選択を採用。テスト規模の数値目標はプロジェクト差を避けるため採用しない |
| [obra/superpowers](https://github.com/obra/superpowers/tree/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills)<br>[調査ノート](../../_scrapes/_repo_notes/obra_superpowers/README.md) | `5bf4e78011075bcfc0dc295f0724994cd123ee71` | `skills/test-driven-development/SKILL.md` | REDの正しい失敗確認、GREENの最小実装、GREEN後のREFACTOR、テスト後に必要なスイートを確認する方針を採用。全体スイートは規約や変更範囲・リスクに応じて実行し、純粋な文書・静的設定・生成物はローカルの適用範囲に合わせて除外 |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/c55ee46073ed923f86ce59a5eb3b6d895095d1b7)<br>[調査ノート](../../_scrapes/_repo_notes/mattpocock_skills/README.md) | `c55ee46073ed923f86ce59a5eb3b6d895095d1b7` | `skills/engineering/implement/SKILL.md` | 型検査、対象テスト、全体テストを段階的に実行する考え方を採用。自動commitと自動reviewは、このリポジトリの明示依頼ルールに合わせて採用しない |

### リポジトリ内の参考資料

| 参考資料 | 参照した内容 | 採用した内容 |
| --- | --- | --- |
| [リポジトリガイドライン](../../../AGENTS.md) | READMEの役割、相対リンク、構成変更時の同期 | TDD skill自身のREADMEとIndexを構成変更時に同期する |
| [skill directory guidelines](../AGENTS.md) | README、SKILL、SPECの役割と参考資料の管理 | 実行手順をSKILL、契約と出典をSPECへ分離する |
| [implementation/SKILL.md](../implementation/SKILL.md) | 挙動変更でTDDを使う判断、実装との責務分離 | TDDは挙動を固定する工程、実装全体はimplementationへ分ける |
| [task-planning/SKILL.md](../task-planning/SKILL.md) | 要件、受け入れ条件、検証方法の計画 | 計画だけの依頼とTDD実行を分離する |
| [verification/SKILL.md](../verification/SKILL.md) | 狭い検証から全体検証へ広げ、結果と未確認事項を報告する方針 | TDDの最終検証と未確認経路の報告へ反映する |
| [git-workflow/SKILL.md](../git-workflow/SKILL.md) | commit、push、PRなどの明示依頼と安全な扱い | TDDの完了とGit操作を分離する |

この一覧は内容を照合して整理した設計根拠です。`tdd` の初出コミット `f3b9a25` に、これらの出典が明示的に記録されていたことを示すものではありません。

## 維持・改善

`SKILL.md` の発動条件、TDDサイクル、テスト方針、完了報告を変更した場合は、この SPEC と README を同じ変更で更新します。誤検出、見逃し、テスト環境の問題、モック過多、テスト不能な経路の扱いで改善が必要になった場合は、発生条件と対応方針を追記します。
