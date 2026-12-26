---
name: herdr-workflow
description: Use Herdr for SSH and remote machine shell work, or when a local Herdr pane is requested or useful for a persistent, visible, or interactive process. Ordinary local shell work can use Codex's shell directly.
---

# Herdr workflow

local machine 上の通常の shell command は Codex の shell で実行します。local Herdr pane は、利用者が指定した場合や、長時間 process の維持・可視性・対話操作など pane を使う具体的な理由がある場合に使います。SSH remote host と remote Herdr machine 上の作業では対応する Herdr pattern を使います。Herdr pane を使う場合、local pattern では `ai-local-<name>` / `ai-local-<name>-shell<M>`、remote pattern では確認済み hostname を含む `ai-<hostname>-<name>` / `ai-<hostname>-<name>-shell<M>` を使います。

## 役割

- **ローカル Codex** は利用者との窓口であり、通常の local shell 作業、必要に応じた local Herdr pane の操作、remote agent への prompt、状態確認、agent 間の指示・結果の中継、承認判断、人への escalation を担う。
- **リモート Codex** は remote Herdr 経路で、確認済み hostname を含む `ai-<hostname>-<name>` tab の pane で作業する。agent 間で直接 prompt を送り合わず、ローカル Codex を経由する。
- **Herdr pane** は必要に応じて shell process を動かす。local Herdr pane は任意で、具体的な必要性がある場合に限って選ぶ。SSH remote shell pane と remote Herdr shell pane は確認済み remote host 上で作業する。
- **利用者** は sudo、認証情報、曖昧または影響の大きい判断を引き受ける。`ai-` pane には秘密情報を入力しない。秘密情報が必要な処理は停止して利用者へ引き継ぐ。`ai-` pane に秘密を入力せず継続できる方法があると利用者が明示した場合だけ再開し、その方法がなければ workflow を止めて状況を報告する。

Codex の内部 shell から `herdr pane run`, `herdr pane read`, `herdr pane wait-output` などの Herdr 操作を呼び、pane を制御できます。local Herdr pane を選ばない通常の local 作業は Codex の shell で実行します。local Herdr pane を選んだ場合と SSH / remote 作業では、project command、test、build、server 起動などを割り当てた Herdr pane で実行します。

## 操作経路を選ぶ

local 作業では Codex の shell を既定にします。local Herdr pane が必要または有用な場合、SSH remote 作業、remote Herdr 作業では対象に合う pattern を選び、その経路の実行手順に従います。

1. **手順書に沿う作業:** 対象の README、runbook、手順書を確認し、指定された実行先・手段に従う。手順が Herdr pane を明示的に求める場合はその pattern を使う。
2. **local 作業:** local machine 上で完了する作業は Codex の shell を基本にする。利用者が local Herdr pane を指定した場合や、process の維持・可視性・対話操作など pane を使う理由がある場合にだけ local-shell pattern を選ぶ。local-shell pattern から SSH を開始しない。
3. **localhost 以外を対象にする作業:** Herdr を必ず使う。手順書またはユーザーの指示が SSH 接続先と手順を示す場合は SSH remote shell pattern を使う。SSH の指示がなく、対象に対応する Herdr machine profile が登録済みで remote Herdr 経路が適切な場合は、その profile を使う。local Codex が remote shell pane を直接使うなら [remote machine shell pattern](./patterns/remote-machine-shell.md)、remote Codex agent に作業を依頼するなら [remote machine agent pattern](./patterns/remote-machine-agent.md) を選ぶ。どちらの経路も指定・確認できない場合は直接実行したり SSH を試したりせず、接続経路をユーザーに確認する。
4. **remote Herdr agent pattern:** remote Herdr 上での agent 作業や複数 agent orchestration が依頼に含まれる、または作業要件に必要な場合に選ぶ。

local Herdr shell、SSH remote shell、remote machine shell は別 pattern として選び、作業中に曖昧に混在させない。local Herdr pane を使う場合は `ai-local-<name>`、remote pane は確認済み hostname を含む `ai-<hostname>-<name>` とし、対応 shell pane は名前の末尾に `-shell<M>` を付ける。通常の local 作業では Herdr pane や workspace を準備しない。local Herdr command に `--machine` は付けず、remote Herdr を使う pattern では登録済みの `--machine <profile>` を付ける。経路の失敗を理由に別 host / 経路へ自動で切り替えない。

SSH 接続、host 照合、認証のいずれかに失敗したら remote-shell 作業を止め、失敗した接続先と内容を報告して、どう続けるかユーザーに判断を求める。別 host、別認証方法、local-shell、remote Herdr へ自動で切り替えない。ユーザーの判断が返るまで SSH に依存する作業を再開しない。

Herdr CLI は環境変数の値に関係なく操作する。実行前に現行 binary の help を確認する。bare `herdr` は TUI を起動または attach するため、CLI discovery に使わない。

## Workspace の作成・再利用

Herdr を使う場合、workspace は独立して完了・レビュー・再開できる一つの成果目標に割り当てる。たとえば一つの不具合対応の調査・修正・レビューは同じ workspace にまとめる。細かな手順や作業フェーズ、Codex agent、shell pane ごとには分けない。同じ成果を main / implementer / reviewer など複数 agent で進める場合は、一つの workspace の中に agent ごとの tab を作る。選んだ Herdr pattern に合う workspace・tab・pane を準備または再利用する。通常の local 作業のためだけに Herdr workspace を作らない。命名、pane 数、分割方向など低リスクな配置判断をユーザーに戻さず、task 名と pattern の既定から決める。

別の依頼が独立した成果を持ち、それぞれ別に完了・レビューできるなら、新しい workspace を作る。同じ依頼を中断後に再開するときは、machine と workspace ID、目的、repository / cwd、現在の状態を照合して既存 workspace を使う。label は作業内容の短い説明に使うが、似た label だけで既存 workspace を選ばない。安全に再利用できる workspace / pane がなければ、task 名から短い label を決めて pattern に従う Herdr server に新しく作る。配置の選択や作成確認だけを理由にユーザーを待たない。同一作業の実行中 pane / agent があれば二重に開始せず状態を確認する。別の進行中作業が同じ checkout を変更し得て、作業を直列化できない場合、または接続先 / cwd を特定できない場合に限り、作業を止めて必要な判断をユーザーに求める。

workspace ID は Herdr server ごとに管理される。local shell と SSH remote shell の両 pattern では local Herdr の workspace を使い、SSH host 上に別の Herdr workspace は作らない。workspace は作業場所を切り替えるものではなく、各 pattern で指定した shell target を変えない。saved remote machine profile を使って remote Herdr を操作する経路では、その remote Herdr 側に workspace を用意する。workflow が local Herdr と remote Herdr の両方を使う場合は、それぞれの server に対応する workspace を一つずつ持ち、machine + workspace ID で個別に識別する。

Herdr workspace を分けても、同じ checkout のファイル変更は分離されない。独立した作業を並行し、変更範囲が重なる場合は作業を直列化するか、利用者と合意して別 worktree を使う。workspace 作成時は選んだ pattern の実行先に対応する cwd を使う。remote cwd は利用者の指定または確認済みの remote workspace から得る。local path から remote path を推測しない。

pane を分割する場合、対象 pane が横長なら `right`、縦長または寸法を安全に読めない場合は `down` を使う。配置を決めるためだけにユーザーへ確認しない。

## 中断・引き継ぎ時のタスク記録

中断や引き継ぎ後の再開に役立つ場合は、セッションで利用中かユーザーが指定した、同じ作業の既存の `task-context` の記録を使う。更新できる場合、ローカル Codex が該当する `context.md` に接続経路、Herdr server（local または登録済み machine profile）と workspace ID、確認済みの実行ホストと cwd、最後に確認した結果、次に確かめることを短く残す。リモートの作業場所は親の `Workspaces` からもたどれるようにする。tab / pane ID は再開に必要な場合に添える。秘密情報や端末出力の全文は省く。

中断すると追跡が難しい長時間処理や変更を始めるときは、更新可能な該当記録があれば、送信前に操作の概要と照合先を残す。送信、完了、変更の反映を確認できた段階で記録を更新し、照合に使えるジョブ ID などを添える。送信前の記録しか残っていない場合は送信の有無を未確認として扱う。

想定外の timeout や切断で結果が不明なまま中断・引き継ぎする場合は、ローカル Codex が更新できる既存の `context.md` に操作の概要、最後に確認した事実、未確認の点、次の照合先を残す。事前に記録していなかった操作も対象にする。結果の取得が途切れた場合は、照合対象となる処理と、その結果を取得できなかった時点を記録する。

### 再開時の照合

中断した作業を再開する際は、記録の有無にかかわらず、選んだ経路の接続・承認手順に従って次を確認する。

1. Herdr server と対象の ID を照合し、[対象制限](#必須の対象制限) に従って所属 tab と pane の label を確認する。記録された ID は対象候補を絞る手掛かりに使う。
2. 既存の shell pane には [入力前の状態確認](#既存の-shell-pane-への入力前に状態を確認する) を適用する。既存の agent は `agent read` で現在の出力と状態を確認する。
3. 選んだ経路の手順で実行ホストと cwd を確かめ、前回の操作の結果を現在の出力、ジョブの状態、成果物などから確認する。元の pane や agent が見つからない場合も、同じ許可済みの経路で確認できる情報を使う。後続作業が処理の完了を必要とする場合は結果を待ち、常駐プロセスは依頼に必要な稼働状態を確認する。一部が反映済みなら残りの範囲を確かめる。状態を確かめられない場合は、再送や結果に依存する作業を保留し、判明した状況と未確認の点を報告する。

未確認として記録した操作の結果が判明したら、ローカル Codex が更新可能な該当の `context.md` で、未確認の記述を確認結果と根拠に置き換え、次の一手を更新する。照合だけで完了した場合も、その結果を残す。

## Codex の起動と初回 prompt

### 起動 command

対話型 Codex は必ず `codex --no-daemon` で起動する。pane の shell prompt から直接起動する場合は `codex --no-daemon` を実行する。Herdr の `agent start --kind codex` で起動する場合は、Codex 固有の引数として `--` の後ろに `--no-daemon` を渡す。

```bash
herdr agent start <live-agent-name> --kind codex --pane <codex-pane-id> -- --no-daemon
```

remote Herdr では同じ command の前に `herdr --machine <profile>` を付ける。`--no-daemon` を `--` より前に置かず、Codex の引数として渡す。

### 初回 prompt

新しい Codex を `ai-<any>` pane で起動したら、作業を依頼する前に shell の使い方を初回 prompt で伝える。これには local Codex と remote Herdr 上の Codex の両方を含む。先に対応する `ai-<any>-shell<M>` pane を用意し、所属 tab と pane label を確認して ID を取得する。既存の shell pane を割り当てる場合は、[入力前の状態確認](#既存の-shell-pane-への入力前に状態を確認する) で入力待ちと確認できたものを指定する。初回 prompt は、shell pane が準備でき、送信先の Codex が指示を受け付けられる状態を確認してから送る。

初回 prompt には次を含める。

- tab / pane label に使った `<any>` 識別子と、担当 role が定義されている場合はその role、対象 machine / workspace、Codex の tab / pane ID
- 使用してよい shell pane の label と ID、照合先となる実行ホストの hostname と cwd。複数ある場合は pane ごとに役割と照合先を示す
- shell command は指定した pane に Herdr CLI 経由で送り、結果も同じ pane から読むこと。Codex 内部 shell は Herdr の control command に限ること
- 指定の shell pane と所属 tab が `ai-` であることを確認し、状態を読み取ること。シェルが入力を待っていると確認できたら `hostname` と `pwd` などを実行し、利用者指定の machine / host / cwd と照合すること。入力可能と確認できない場合や接続先が不一致の場合は状況を報告すること
- 秘密情報を `ai-` pane に入力しないこと、sudo や認証が必要になったら停止して利用者へ引き継ぐこと
- 実際に確認した hostname と cwd、その照合結果や未確認事項を報告し、実作業の指示を待つこと

ローカル Codex は、作業に使う各 shell pane の hostname と cwd が指定値に一致したことを報告から確認し、送信先の agent が指示待ちになってから作業 prompt を送る。

初回 prompt の例:

```text
あなたの識別子は <any> です。担当 role が定義されている場合は <role> です。対象は machine <machine>、workspace <workspace-id>、tab ai-<any>（tab ID: <tab-id>）、Codex pane ai-<any>（pane ID: <codex-pane-id>）です。
shell command は次の Herdr pane だけで実行してください。
- label: ai-<any>-shell1 / pane ID: <shell-pane-id> / 照合先 hostname: <expected-hostname> / 照合先 cwd: <expected-cwd>
Codex 内部 shell は Herdr control command に限り、project command は `herdr pane run` で上記 pane に送り、出力もその pane から確認してください。指定の shell pane と所属 tab の ID と ai- label を照合してから、`pane read` などで状態を確認してください。シェルがコマンド入力を待っていると確認できたら hostname と pwd を実行し、指定された接続先と cwd に合うか照合してください。入力可能と確認できない場合、接続先や cwd が不明または不一致の場合、認証や秘密情報の要求がある場合は、入力を保留して報告してください。秘密情報を ai- pane に入力してはいけません。
実際に確認した hostname と cwd、その照合結果や未確認事項を報告し、実作業の指示を待ってください。
```

この初回 prompt は shell routing の運用指示であり、Codex の内部 shell を技術的に無効化するものではない。追加制限が必要なら Codex 側の tool / permission 設定を別途確認する。既存 Codex の shell pane や接続先を変更した場合、または初回 routing 指示を確認できない場合は、既存 agent の出力と状態を確認する。承認や回答を待っていれば [承認と人への引き継ぎ](#3-承認と人への引き継ぎ) に従う。agent が指示待ちになったら、同じ手順で shell pane を確認し、作業 prompt の前に初期指示を送り直す。

## 必須の対象制限

### tab / pane の命名

Codex pane がある場合は tab label と Codex pane label を同じにする。local shell pattern は `ai-local-<name>`、SSH remote shell と remote machine agent pattern は接続先で確認した hostname を含む `ai-<hostname>-<name>` とする。remote machine shell pattern では tab を `ai-<hostname>-<name>`、remote shell pane を `ai-<hostname>-<name>-shell<M>` とし、remote Codex pane は作らない。既存の手順にある `ai-<any>` の `<any>` は、local では `local-<name>`、remote では `<hostname>-<name>` に置き換える。`<name>` は role、作業名、目的などを見分ける短い識別子である。対応する shell pane は同じ名前に `-shell<M>` を付け、番号は名前ごとに `shell1`, `shell2`, ... とする。例は `ai-local-build` / `ai-local-build-shell1`、remote hostname が `buildhost` の場合は `ai-buildhost-main` / `ai-buildhost-main-shell1`。Herdr machine profile の表示名を hostname の代わりに使わない。

同じ machine + workspace 内では `<name>` を重複させない。同じ role や目的の agent を複数置く場合は、`ai-buildhost-api` / `ai-buildhost-ui` のように hostname prefix の後に担当範囲を区別できる識別子を置く。remote hostname は pane label に含めるが、Herdr machine profile 名は含めない。実操作は machine + workspace ID + tab / pane ID で特定する。

### `ai-` の確認

Codex が既存の tab または pane を操作する前に、対象 pane 自身と所属 tab の label が**両方とも** `ai-` で始まることを確認する。どちらか一方でも `ai-` で始まらない tab / pane は Codex の操作対象にせず、その pane の内容や状態を参照しない。具体的には、terminal 内容・output・cwd・実行中 process の取得や確認、read、focus、入力、shell 実行、rename、move、close を行わない。

対象を探すための一覧から確認できる項目は、次に限る。

- workspace: workspace ID と label
- tab: tab ID、workspace ID、label
- pane: pane ID、workspace ID、tab ID、label
- Herdr machine profile: profile ID、label、enabled state

Herdr の workspace / tab / pane 一覧には、focus、件数、cwd、agent 状態、session 情報、tokens など許可項目以外の metadata も含まれ得る。machine profile の一覧には SSH target や remote session なども含まれ得る。生の一覧出力を Codex に表示・読ませず、`jq` や Python などで許可した fields だけに絞ってから確認する。絞り込みができない場合は一覧を読まずに止め、利用者に対象を特定してもらう。一覧 metadata は `ai-` 対象や接続先 profile を選別するためだけに使い、非 `ai-` pane の内容・状態を調べたり、その pane を報告対象として取り上げたりしない。label は許可対象の判定と表示用であり、ID の代わりに使わない。Herdr CLI 自体は `ai-` prefix を強制しないため、各操作前の確認を省略しない。

pane の分割方向を選ぶために `herdr pane layout --pane <pane-id>` を使う場合は、所属 tab と pane の label が `ai-` で始まることを確認してから実行する。layout response には同じ tab の複数 pane の情報が含まれるため、生の JSON を Codex に表示・読ませず、`jq` や Python などで対象 pane ID に一致する `rect.width` と `rect.height` だけを抽出する。ほかの pane の ID・寸法、focus 情報などは読まない。対象 pane の寸法だけに絞れない場合は既定の `down` で分割する。

### 新規作成時だけの初期命名

Herdr の workspace 作成は初期 tab と root pane も作成するが、その場で pane label を指定できない。新しく作った対象に限り、作成レスポンスで得た ID を使って直ちに命名する。local shell の task tab は `ai-local-<name>`、直接 shell pattern の root pane は `ai-local-<name>-shell1` とする。remote hostname をまだ検証していない新規 task では、tab / root pane を `ai-remote-bootstrap-<name>` としてから接続先を確かめる。SSH pattern は指示された SSH 接続後に `hostname` を確認し、host が一致した場合だけ指定 remote cwd へ移動して `pwd` を照合する。remote machine pattern は選択した profile の pane から `hostname` / `pwd` を確認する。host / cwd が一致したら remote shell pane を最終名へ rename する。remote Codex agent pattern は root pane を `ai-<hostname>-<name>` にし shell pane を `ai-<hostname>-<name>-shell<M>` にする。既存 pane は rename しない。

この例外は今回作成した tab / pane に限る。作成直後に両方の `ai-` label と ID を確認してから、その pattern に必要な hostname / cwd の確認を行う。SSH 接続は秘密入力を要しない方法に限る。host / cwd が一致しない場合は停止し、既存 pane に切り替えない。既存 pane を rename して対象へ取り込んではならない。新規 split で pane label を作成時に指定できない場合は、返された pane ID をすぐ最終 label に rename する。

### machine と ID

- local Herdr command では `--machine` を省略する。
- remote の Herdr command は、保存済み machine profile の ID または一意な label を `--machine <profile>` で指定する。TUI 上で machine を選択しても、実行中 pane の CLI routing は変わらない。
- remote command はすべて同じ `--machine <profile>` を付ける。local の ID や `--current` を remote target として使わない。
- workspace / tab / pane / live agent の ID と live agent name は Herdr server ごとに解決する。人が読む tab の座標は **machine + workspace ID + tab label** とし、実操作は一覧から取得した **machine + workspace ID + tab ID / pane ID** を使う。label が別 machine や workspace で再利用されてもよい。
- 同じ machine + workspace 内では tab label / `<any>` 識別子を重複させない。別 workspace / machine では再利用できる。
- machine profile の追加、削除、有効化、無効化や remote Herdr server の install / restart は、この skill だけを理由に行わない。接続設定がない、無効、または認証待ちなら利用者へ引き継ぐ。

## Herdr shell pane を使う場合

local 作業で Herdr pane を使う具体的な理由がある場合と、SSH / remote machine pattern を選んだ場合に適用します。local Herdr pane は任意です。local Herdr を選んだ場合と SSH remote-shell は local Herdr workspace を使い、remote machine pattern は登録済み profile が指す remote Herdr workspace を使います。選んだ経路で task に合う workspace / tab / pane を再利用または作成し、配置のためだけにユーザーの UI 操作を待ちません。現在の Codex pane が `ai-` でなければ操作せず、pattern に合う新しい task pane を作ります。直接 shell pattern では root pane を shell として使い、別の Codex agent を重複して起動しません。

1. 選択した Herdr pattern に対応する shell pane を使う。通常の local 作業で local Herdr pane を選ばない場合、この節の準備と routing は不要です。local Herdr shell pattern と SSH remote shell pattern を一つの作業中に曖昧に混在させません。
2. 作業 shell pane の label と所属 tab がともに `ai-` で始まることを確認する。pane は担当 Codex の tab に属し、選んだ pattern の命名規則に合わせる。local shell pattern では `ai-local-<name>-shell<M>` とする。既存の非 `ai-` pane を rename して対象に取り込まない。
3. 選択した pattern の Herdr server に同じ作業の適切な workspace / pane がなければ、既存 ai workspace に task tab を作るか、新規 workspace を作る。direct shell pattern は root pane を shell として使い、agent pattern は root Codex pane と shell pane を用意する。作成応答の ID ですぐ `ai-` label を付け、作成時に `--no-focus` を指定できる場合は現在の focus を保つ。hostname 未検証の新規 remote pane は `ai-remote-bootstrap-<name>` とし、接続先 / cwd 照合後に pattern の最終名へ rename する。既存の非 `ai-` pane は操作・rename しない。
4. 既存の shell pane を使う場合は、初回 prompt や確認コマンドを送る前に [入力前の状態確認](#既存の-shell-pane-への入力前に状態を確認する) を行う。
5. Codex agent を起動する pattern では [初回 prompt](#初回-prompt) で host / cwd の照合を指示し、結果を待つ。直接 shell pattern では local Codex が `hostname` と `pwd` などの非変更 command を pane 経由で実行し、pattern で指定した machine / host と cwd を照合する。SSH の接続先が未確認なら、指示された SSH 接続だけを行い、最初に `hostname` を照合する。一致した場合に限り、指定された remote cwd へ移動して `pwd` を照合する。一致しない、または接続状態が特定できない場合は作業を止める。
6. 中断した作業では [再開時の照合](#再開時の照合) を済ませてから残りの project command を送る。local Herdr pane と SSH remote-shell では、local Herdr の `herdr pane run <shell-pane-id> "<command>"` で割り当てた shell pane に送り、`pane wait-output` / `pane read` で結果を確認する。local Herdr command に `--machine` は付けない。通常の local 作業は Codex の shell で実行する。

### 既存の shell pane への入力前に状態を確認する

対象制限を満たす shell pane を再利用するときは、確認コマンドを含む入力を送る前に、`pane read` などの読み取り操作で現在の状態を確認する。シェルがコマンド入力を待っていると確認できた pane に送る。実行中や入力先が不明の場合は状態の観察を続けるか、必要に応じて同じ経路の別の入力可能な作業用 pane を使う。

### 選択した local / SSH pattern の手順

local Herdr pane が必要または有用な場合と SSH 作業の詳細は、それぞれ [local shell](./patterns/local-shell.md) と [SSH remote shell](./patterns/ssh-remote-shell.md) に従います。

どちらの pattern でも一覧は許可 fields に絞り、非 `ai-` pane は参照・操作しない。

## remote Herdr 経路の開始手順

以下は remote Herdr machine profile を使う経路に適用する。通常の local machine 作業では Codex の shell を使い、local Herdr pane が必要な場合は上の local Herdr shell pattern に従う。SSH remote host では SSH remote shell pattern を使う。remote machine shell pattern は local Codex が登録済み profile を通じて shell pane を直接操作し、remote machine agent pattern は remote Herdr 上で Codex agent を起動する。

### 1. Herdr と対象 machine を確認する

Herdr CLI の操作可否を `HERDR_ENV` の有無や値で判断しない。`HERDR_ENV` を確認・設定・解除せず、Herdr binary の `herdr --help` と必要な command group の help を現行 syntax の根拠にする。bare `herdr` は TUI を起動または attach するため、CLI discovery に使わない。

remote machine は利用者が指定した profile を使う。指定がなければ `herdr machine list --json` から profile ID、label、enabled state だけを抽出して候補を確認し、接続先を一意に判断できないときは利用者に選んでもらう。必要な項目だけに絞れない場合は一覧を読まず、profile の指定を利用者に求める。saved profile の接続状態は `herdr machine status <profile> --json` で確認する。remote command の API forwarding には両端の対応と稼働中かつ互換性のある remote server が必要である。失敗時に local へ誤 routing せず、状態を報告する。

### 2. remote machine 上の workspace を選ぶ

上記の作業単位ルールに従い、同じ machine 上で同じ work unit の workspace があり、repository / cwd と状態も一致すると確認できる場合は再利用する。安全に再利用できる候補がなければ、task label と確認済み remote cwd で新しい remote workspace を作る。workspace・tab・pane の名前や配置のためだけにユーザーを待たない。remote cwd は利用者の指定または確認済みの remote workspace から得る。local path から remote path を推測せず、対象 repository / cwd が特定できない場合、または同じ作業の実行中 agent と競合する場合だけ作業を止めて確認する。

### 選択した remote pattern の手順

local Codex が shell pane を直接使う場合は [remote machine shell](./patterns/remote-machine-shell.md)、remote Codex agent を使う場合は [remote machine agent](./patterns/remote-machine-agent.md) の詳細手順に従う。

### 3. 承認と人への引き継ぎ

ローカル Codex は remote agent の blocked UI を読む。依頼された作業の範囲内で、影響が限定され判断が明確な通常の approval は、ローカル Codex が応答してよい。Codex 自身の approval dialog に prompt を重ねず、状態と dialog を確認してから、`agent send-keys` で表示された UI に応答する。dialog の選択肢や必要な key を推測しない。

次の場合は自動で応答せず、利用者へ説明して判断を仰ぐ。

- sudo / privileged operation を開始する必要がある。
- password、token、private key などの秘密情報が必要である。
- 削除、不可逆な変更、影響範囲の広い操作、外部への副作用がある。
- 表示された要求が曖昧、依頼範囲外、または安全に判断できない。

sudo などの command は送る前に利用者へ目的と影響を示して許可を求める。Codex は password、token、private key などの秘密情報を `ai-` pane に入力せず、利用者にもその pane への入力を依頼しない。秘密情報が必要になったら remote agent の作業を止めて利用者へ引き継ぐ。`ai-` pane に秘密を入力せず継続できる方法があると利用者が明示した場合だけ再開し、その方法がなければ workflow を止めて状況を報告する。Codex は非 `ai-` pane をそのために参照・操作せず、秘密情報を prompt、`pane send-text`、command argument、ログ、結果報告にも含めない。

`blocked` は approval または質問 UI を Herdr が認識した状態である。blocked の agent に `agent prompt` を送ると拒否される。まず `agent read` で内容を確認し、通常の delegated approval はローカルから `herdr --machine <profile> agent send-keys <agent-or-pane-id> <key>` で返し、人の判断が必要なら停止して引き継ぐ。利用者に `ai-` pane で非秘密の入力を依頼する場合は、machine、workspace ID、tab / pane label と ID、求める操作を明示する。秘密情報が必要な入力は `ai-` pane では行わず、前述の手順で引き継ぐ。

### 4. 完了と失敗時

完了した workflow の workspace、tab、pane、Herdr server は自動で閉じず、利用者が結果を確認して再開できるよう残す。最後に machine、workspace ID、agent/tab/pane の状態、作業結果、未完了事項、人の追加操作を報告する。

- SSH 接続・認証・host 照合の失敗は上記の SSH remote shell 手順に従い、状況を報告してユーザーの判断を待つ。その他の Herdr remote mutation は失敗や timeout 後も未適用と決めつけず、現在状態を確認してから再試行を判断する。
- agent が `unknown`、blocked の理由が不明、shell の実行結果が読めない場合は成功扱いにせず、状況を報告して止める。
- 結果を確認できないまま中断・引き継ぎする場合は、更新できる [既存のタスク記録](#中断引き継ぎ時のタスク記録) に未確認の操作と照合先を残す。
- machine authentication が必要なら利用者へ引き継ぐ。利用者の代わりに SSH 認証を完了したり、remote server を更新・再起動したりしない。
- 対象が意図しない machine / workspace / tab に解決された場合は直ちに停止し、別 target に再送しない。
- workflow 完了後の pane / workspace の close、server stop、agent 終了は利用者から明示された場合だけ行う。

## 参照資料

採用した仕様、固定 commit、設計理由は [SPEC.md](./SPEC.md) に記録する。外部 Herdr repository は実行時依存ではない。
