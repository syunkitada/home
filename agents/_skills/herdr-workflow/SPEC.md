# Herdr workflow の仕様と設計根拠

この文書は [SKILL.md](./SKILL.md) の運用契約、設計判断、参考資料、保守方針を記録する。利用者向けの入口は [README.md](./README.md)、パターン別の適用場面と図は [patterns/README.md](./patterns/README.md) および各 pattern ファイルに記載する。

## 適用範囲

必要に応じて local Herdr の `ai-<any>` / `ai-<any>-shell<M>` pane で local machine 上の作業を行う経路、SSH 接続後の remote shell 作業を行う経路、登録済み remote machine profile を通じて local Codex が remote Herdr の shell pane を直接使う経路、および remote Herdr 上の Codex agent / shell pane を連携させる経路に適用する。通常の local shell 作業は Codex の shell で行い、この skill の pane routing は適用しない。Herdr を使わない agent orchestration にも適用しない。

この skill は、SSH / remote machine 上の shell 作業、または local Herdr pane を使う具体的な理由がある作業で使う。通常の local shell 作業や shell を使わない説明・相談だけの依頼には適用しない。local pane は利用者が指定した場合、または process の維持・可視性・対話操作などの利点がある場合に選ぶ。

## 公開契約

| 項目 | 契約 |
| --- | --- |
| 主な役割 | local Codex が唯一の利用者窓口・orchestrator になる |
| remote agent への指示 | prompt、結果、agent 間の伝達は local Codex が仲介する |
| shell 実行 | 通常の local 作業は Codex の shell で行う。local Herdr pane を選んだ場合と SSH / remote machine 上の作業では、project shell command は割り当てた Herdr pane で実行する。pane を使う場合、Codex 内部 shell は Herdr control command に使える |
| Codex 起動時 | 対話型 Codex は `codex --no-daemon` で起動する。Herdr `agent start` では `-- --no-daemon` を渡し、shell pane を先に用意してから初回 prompt で識別子、担当範囲、対象 ID、shell routing を伝える。担当 role があればそれも含める |
| 接続経路 | local Herdr shell pattern を選んだ場合は `ai-local-<name>` を使う。通常の local 作業では Codex の shell を使う。SSH remote shell と remote machine shell / agent は確認済み hostname を含む `ai-<hostname>-<name>` を使う。remote Herdr の操作には登録済み `--machine <profile>` を付ける |
| 経路選択 | 通常の local 作業では Codex の shell を使う。runbook が Herdr pane を明示的に求める場合はその指定に従う。localhost 以外を対象にする作業では Herdr を使う。SSH remote-shell はユーザーまたは依頼に関連する docs / runbook が SSH 接続先と手順を示す場合だけ開始する。登録済み remote machine profile を使う場合は、local Codex が shell を直接使うか remote Codex agent に作業を委ねるかで pattern を選ぶ。失敗時は報告してユーザーの判断を待ち、別 host / 経路へ自動 fallback しない |
| 操作対象 | `ai-` tab と pane のみ。両方の label を確認し、machine / Herdr ID で対象を特定する。非 `ai-` pane は一覧選別に必要な ID・label・所属関係以外を参照・操作しない |
| profile 選択 | machine profile の一覧では ID、label、enabled state だけを確認し、SSH target と remote session は参照しない。必要項目だけを抽出できなければ利用者に profile を指定してもらう |
| workspace / pane 準備 | Herdr pattern を選んだ場合、local Codex が対象 server 上の適切な workspace / tab / pane を再利用する。安全に再利用できるものがなければ task 名から決めて作成し、配置や命名だけを理由にユーザーを待たない。通常の local 作業では Herdr workspace / pane を作らない |
| 初期命名 | Codex による rename は、作成レスポンスの ID を使う新規 tab / pane に限る。hostname 未検証の remote task は `ai-remote-bootstrap-<name>` から始め、host / cwd 確認後に各 pattern の最終名へ rename する。既存対象は rename しない |
| workspace | 一つの独立して完了・レビュー・再開できる作業単位ごとに一つ、Herdr server ごとに管理する。同じ work unit の agent は同じ workspace の別 tab に置き、再開時は machine と workspace ID、目的、repository / cwd、状態を確認して再利用する |
| 作業開始 | Herdr pattern を選んだ場合は、その pattern が定める Herdr server で workspace・pane を準備し、remote 作業では hostname / cwd を照合してから依頼済み作業を開始する。認証、対象不一致、cwd 不明、競合など実質的な停止条件だけをユーザーに確認する |
| 承認 | 明確に依頼範囲内で低影響の通常 approval は local Codex が扱い、privileged / credential / destructive / ambiguous な要求は人へ escalation する |
| 対話入力 | 利用者は `ai-` pane に非秘密の入力を直接行える。秘密情報は `ai-` pane に入力せず、必要な場合は停止して利用者へ引き継ぐ。秘密を `ai-` pane に入力せず継続できる方法がなければ workflow を止める |
| 終了時 | workspace / pane / server を自動 close / stop せず、利用者の確認と再開のために残す |

## 確定した設計判断

### workspace、tab、pane の識別

- local shell の tab / Codex pane は `ai-local-<name>` とし、remote route の tab label と Codex pane label（Codex pane を使う pattern の場合）は確認済み hostname を含む `ai-<hostname>-<name>` とする。`<name>` は担当 role、作業名、目的などを表す短い識別子であり、必ず role を表す必要はない。例は local の `ai-local-build` と、remote hostname が `buildhost` の role 名 `ai-buildhost-main` / `ai-buildhost-reviewer`、作業名 `ai-buildhost-incident-482`。同じ machine + workspace 内では `<name>` を一意にする。
- 同じ machine + workspace 内では tab label を一意にする。別 workspace / machine では同じ label を使える。
- Codex を起動する pane は tab 内に一つだけ置き、tab label と同じ名前にする。remote machine shell pattern では remote Codex pane を起動せず、tab の root pane を `ai-<hostname>-<name>-shell<M>` の shell pane として使う。
- shell pane は同じ target prefix と name を引き継ぎ、local では `ai-local-<name>-shell<M>`、remote では `ai-<hostname>-<name>-shell<M>` とする。`M` は agent ごとに 1 から付ける。
- remote machine shell は登録済み profile を通じて remote Herdr workspace を使い、`ai-<hostname>-<name>` tab 内の `ai-<hostname>-<name>-shell<M>` pane を local Codex が直接操作する。この pattern では remote Codex pane / agent を起動しない。
- remote pane label には実際の hostname を含め、Herdr machine profile 名は代わりに使わない。利用者向けの座標は machine + workspace ID + tab label とし、実操作は machine + workspace ID + tab / pane ID で行う。表示 label は ID ではない。
- tab / pane の表示名は machine や workspace をまたいで再利用できる。Herdr の live agent name は server 内で一意なため、workspace ID を含む別名を使う。
- local Herdr 経路では Herdr target は local machine の workspace / tab / pane ID で特定する。SSH shell の場合は接続先で確認した remote hostname を tab / pane label に含める。
- workspace / tab / pane の一覧で確認できるのは、それぞれの ID と label、tab の workspace ID、pane の workspace ID と tab ID に限る。一覧には focus、件数、cwd、agent 状態、session 情報、tokens なども含まれ得るため、生の一覧出力は読まず、`jq` や Python などで許可 fields に絞ってから確認する。絞れない場合は一覧を読まず利用者へ引き継ぐ。非 `ai-` pane は除外対象として扱い、それ以上の内容・状態参照、報告、操作をしない。
- pane の分割方向を決めるための `pane layout --pane <pane-id>` は、所属 tab と pane の label が `ai-` であることを確認してから使う。response には同じ tab の複数 pane の情報が含まれるため、生の JSON を Codex に表示・読ませず、対象 pane IDに一致する `rect.width` と `rect.height` だけを抽出する。ほかの pane の ID・寸法、focus 情報は読まない。対象 pane の寸法だけに絞れない場合は既定で `down` を使う。

### workspace と agent の配置

- 一つの workspace は、独立して完了・レビュー・再開できる成果目標一つに割り当てる。たとえば一つの不具合対応の調査・修正・レビューは同じ workspace にまとめる。手順、フェーズ、agent、shell pane ごとには分けない。main / implementer / reviewer は同じ成果目標に取り組むなら同じ workspace の別 tab に置く。
- 別々に完了・レビューできる独立した依頼には、それぞれ新しい workspace を作る。同じ依頼を再開するときは machine + workspace ID、目的、repository / cwd、現在の状態を照合する。workspace label は task の短い説明であり、label の類似だけを再利用の根拠にしない。
- Herdr pattern を選んだ作業では local Codex がその Herdr server 上に workspace / pane を準備または再利用する。既存 workspace を同一作業・repository・cwd と照合できなければ、依頼内容から短い label を決めて作成する。workspace / pane の作成や命名だけを理由にユーザーへ確認しない。通常の local shell 作業では Herdr workspace / pane を作らない。
- workspace ID は Herdr server ごとに管理する。local Herdr shell / SSH shell 経路は SSH host 上に Herdr workspace を作らず、local Herdr の workspace を使う。通常の local 作業には Herdr workspace を作らない。remote Herdr 経路では指定した remote server に workspace を作る。一つの論理的な作業単位が local と remote の両経路を使う場合、それぞれの server に対応する workspace を持つ。
- Herdr workspace は filesystem / Git checkout を分離しない。別 workspace の並行作業で変更範囲が重なる場合は直列化するか、利用者と合意して worktree を分ける。
- 対話型 Codex は必ず `codex --no-daemon` で起動する。Herdr の `agent start --kind codex` では `--` より後ろに `--no-daemon` を渡し、remote Herdr の場合も同様にする。
- 新しい local / remote Codex を起動したら、作業を依頼する前に初回 prompt を送る。既存 shell pane を割り当てる場合は、ローカル Codex が入力待ちを確かめてから送る。prompt には tab の `<any>` 識別子、担当範囲と作業目的、担当 role が定義されていればその role、machine / workspace / tab / pane の ID、使用する `ai-<any>-shell<M>` の label と pane ID、pane ごとの照合先 hostname と cwd、Herdr 経由で shell command を実行する指示、秘密情報の禁止を含める。agent は入力待ちを確認してから hostname と cwd を照合する。ローカル Codex は両方の一致が報告され、agent が指示待ちになってから実作業を依頼する。
- shell pane や接続先を変更した場合、または再利用する agent に初回 routing 指示が伝わっているか確認できない場合は、同じ確認を経て作業 prompt の前に初回指示を送り直す。
- workflow 完了後も pane と workspace を残し、cleanup は明示依頼がある場合だけ行う。

### `task-context` との連携

- 連携は中断・引き継ぎ後の再開に役立つ場合に限る。ローカル Codex が、同じ作業の既存 `context.md` を更新できる場合に、確認済みの実行先、Herdr server と workspace ID、最後の結果、次の確認事項を記録する。中断すると追跡が難しい操作は送信前に記録し、送信・完了・反映を確認した時点で更新する。タスクフォルダはセッション単位、Herdr workspace は成果目標と server 単位で管理する。
- 結果が不明なまま中断する場合は、事前の記録がない操作も対象とする。ローカル Codex が、最後の確認結果、未確認の点、照合先を既存の更新可能な記録に残す。remote agent は、自分が確認した事実と未確認の点をローカル Codex に報告する。再開時に結果が判明したら、以前の未確認事項を確認結果と根拠に置き換え、次の一手を更新する。
- SSH remote shell では Herdr server は local、実行ホストと cwd は SSH 接続先のものとして記録する。再開時は既存 pane を読み取り、シェルが入力可能だと確認してから照合コマンドを送る。前回の処理と反映範囲を確認してから再送を判断する。元の pane や agent がなくても、確認できる情報から照合する。Herdr が示す `blocked` は観測結果として扱い、タスクの `status` は残作業の進行可否で決める。

### local shell、SSH remote shell、remote machine shell

- 通常の local 作業では Codex の shell を使う。local Herdr pane は、利用者が指定した場合や process の維持・可視性・対話操作などの具体的な理由がある場合に使う。手順書に沿うという理由だけで local Herdr pane を必須にしない。localhost 以外の対象では適切な Herdr pane 経由で作業する。
- SSH remote shell pattern はユーザーの指示、または依頼に関連する docs / runbook が接続先と SSH 手順を示している場合だけ使う。明示がなければ SSH を始めない。明示があれば local Codex 自身が local Herdr workspace / tab / root shell pane を自動で準備または再利用し、pane から指示された SSH 接続を行う。接続先と cwd を確認した後に依頼済みの作業を開始する。SSH 経路では remote Herdr workspace や remote Codex agent を作らない。
- SSH 接続、認証、接続先照合に失敗したら remote 作業を止め、失敗した host と内容を報告して続行方法をユーザーに判断してもらう。判断があるまで再試行や fallback を行わない。
- local Herdr shell pattern を選んだ場合は `ai-local-<name>` tab / Codex pane と `ai-local-<name>-shell<M>` pane を使い、SSH 接続を開始せず local shell だけで作業する。例は `ai-local-main` / `ai-local-main-shell1`。選ばない通常の local 作業は Codex の shell で実行する。
- SSH remote shell pattern は確認済み hostname を含む `ai-<hostname>-<name>` tab / Codex pane と `ai-<hostname>-<name>-shell<M>` pane を使う。project command は確認済み SSH session を通じて remote host 上だけで実行する。local Herdr は pane の制御を担当する。
- remote machine shell pattern は、事前登録済みの Herdr machine profile を使う。local Codex が `herdr --machine <profile>` で remote Herdr の workspace / pane を操作し、remote Herdr が管理する `ai-<hostname>-<name>-shell<M>` pane に project command を送り、local Codex が結果を確認する。SSH session も remote Codex agent も起動しない。
- local Herdr shell と SSH remote shell は local Herdr を使い、`--machine` を付けず、別々の pattern として選ぶ。local Herdr shell pattern は任意で、通常の local 作業には使わない。remote machine shell は登録済み `--machine <profile>` を使う。remote pattern の label には確認済み hostname を含め、`hostname` / `pwd` などで実行先を照合する。
- 秘密情報は `ai-` pane に入力しない。SSH 認証や再認証で秘密入力が必要なら停止し、利用者へ引き継ぐ。SSH agent など秘密入力を要しない認証方法を用意できなければ workflow を止める。
- SSH disconnect、unexpected prompt、接続先不一致で停止し、local machine へ fallback しない。再開時に接続先や履歴の安全性を確認できない場合は新しい SSH shell pane を使う。
- remote machine profile の未登録、接続失敗、接続先不一致では作業を停止して状況を報告し、ユーザーの判断を待つ。自動で SSH 接続へ切り替えたり、profile を新規登録したりしない。

### shell command と対話入力

- Herdr は raw terminal の pane command と、recognized agent の agent command を分けている。remote Codex の shell tool は Herdr CLI を呼ぶ control channel として使い、実際の project command は shell pane に送る。
- shell routing は prompt / skill による運用規則であり、Herdr CLI 単体は Codex の内部 shell 使用を禁止しない。強制的な制限が必要なら別途 Codex tool policy が必要。
- local Codex は remote agent を Herdr の agent surface から prompt / read / wait する。remote Codex は自身の Herdr context で sibling shell pane を操作する。
- `pane run` の成功は command の受理を示すだけで、実行完了を保証しない。結果を pane output から確認する。
- sudo command を送る前に人の判断を求める。password、token、private key などの秘密情報は `ai-` pane に入力せず、必要な場合は作業を止めて人へ引き継ぐ。Codex は非 `ai-` pane を参照・操作しない。秘密を `ai-` pane に入力せず継続できる方法があると利用者が明示した場合だけ再開し、その方法がなければ workflow を止める。

### 承認

Upstream Herdr skill は blocked UI を読んでから利用者へ尋ねるよう案内している。この workflow ではユーザーが明示した仲介方針に合わせ、local Codex が明確に依頼範囲内の通常 approval だけを扱う。remote agent 自身は approval を自動で選ばず、local Codex が dialog を読み、必要なら人に escalation する。Herdr が blocked と判定した agent に `agent prompt` を送らず、dialog を確認してから agent key を操作する。

## Herdr CLI と環境変数

この workflow は `HERDR_ENV` の有無や値を Herdr 操作の条件にしない。操作前に環境変数を確認・設定・解除せず、新規 workspace、tab、pane の作成時にも `HERDR_ENV` を注入しない。CLI syntax は利用する machine の `herdr --help` と該当 command group の help で確認する。

## 参考資料

外部 repository は実行時依存ではない。参照元の全体 snapshot と調査ノートは [herdrdev_herdr 調査ノート](../../_scrapes/_repo_notes/herdrdev_herdr/README.md)、取得・revision lock は [`mygit.yaml`](../../_scrapes/mygit.yaml) と [`mygit.lock.yaml`](../../_scrapes/mygit.lock.yaml) で管理する。

| 参照資料 | 固定 commit | 参照した内容と採用 |
| --- | --- | --- |
| [herdrdev/herdr: `skills/herdr/SKILL.md`](https://github.com/herdrdev/herdr/blob/e8d7d9705a7a2c89cef4dd42079379f05685af87/skills/herdr/SKILL.md)<br>[調査ノート](../../_scrapes/_repo_notes/herdrdev_herdr/README.md) | `e8d7d9705a7a2c89cef4dd42079379f05685af87` | machine forwarding、ID に基づく操作、agent / pane command の選び分け、blocked / timeout 後の再確認を採用。upstream の `HERDR_ENV` 条件は、この workflow では環境変数に依存しないという方針に合わせて採用しない。 |
| [Agent automation](https://github.com/herdrdev/herdr/blob/e8d7d9705a7a2c89cef4dd42079379f05685af87/docs/next/website/src/content/docs/agent-automation.mdx) | 同上 | workspace/tab/pane と agent の責務、shell pane での通常 command、agent lifecycle の違いを採用。 |
| [Connecting machines](https://github.com/herdrdev/herdr/blob/e8d7d9705a7a2c89cef4dd42079379f05685af87/docs/next/website/src/content/docs/connecting-machines.mdx) | 同上 | saved machine profile と remote server を使うこと、認証や remote server setup を勝手に行わないことを採用。 |
| [CLI reference](https://github.com/herdrdev/herdr/blob/e8d7d9705a7a2c89cef4dd42079379f05685af87/docs/next/website/src/content/docs/cli-reference.mdx)<br>[Pane schema](https://github.com/herdrdev/herdr/blob/e8d7d9705a7a2c89cef4dd42079379f05685af87/src/api/schema/panes.rs) | 同上 | ID を作成応答から取得すること、command syntax と `pane layout` を installed binary で確認すること、pane label の初期設定に関する制約を確認。workspace / tab / pane の list response と machine profile は必要 fields に絞り、layout は対象 pane の `rect.width` / `rect.height` だけを読む。 |
| [Concepts](https://github.com/herdrdev/herdr/blob/e8d7d9705a7a2c89cef4dd42079379f05685af87/docs/next/website/src/content/docs/concepts.mdx) | 同上 | workspace / tab / pane / agent / session の概念と pane の永続性を採用。 |

Herdr の仕様や command 名は更新されるため、実行時は必ず利用する machine の `herdr --help` と該当 command group を確認する。調査時点で local / remote binary のバージョン、profile、remote server compatibility、remote zsh startup は未確認であり、skill で実行前に確認する。

## 詳細手順の配置

SKILL.md には共通の経路選択、workspace・pane の安全規則、承認境界を置き、選択後に使う実行手順は対応する `patterns/` 文書へ分ける。経路固有の手順を変更した場合は、その pattern 文書と patterns/README.md を同期する。

## 保守方針

- `SKILL.md` の prefix guard、bootstrap exception、machine routing、approval / human-input boundary、shell routing、workspace lifecycle を変更した場合は、この SPEC、README、該当する pattern ファイルの説明も同期する。
- Codex 起動時の初回 prompt や shell pane routing を変更した場合も、この SPEC、README、該当する pattern ファイルの説明を同期する。
- Codex 起動 option を変更した場合は Herdr の `agent start` が引数を受け渡す syntax と Codex の現行 help を確認してから同期する。
- Herdr の CLI syntax や remote forwarding を変更する場合、固定 commit の根拠を再調査し、必要なら `agents/_scrapes/` の manifest / lock と調査ノートを更新する。無関係な repository の lock は変更しない。
- `ai-` prefix は Herdr 自体が強制する権限境界ではなく、この skill の運用規約である。実行前の label と ID 確認を省略しない。
