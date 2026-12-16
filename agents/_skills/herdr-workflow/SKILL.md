---
name: herdr-workflow
description: Use local-shell, SSH remote-shell, or a pre-registered Herdr machine shell for tasks that need shell commands, even when the user does not mention Herdr. Do not use for discussion-only requests that need no shell. Choose by target and route; start SSH only when the user or relevant instructions direct it, and use a remote Herdr agent when remote Codex work is needed.
---

# Herdr workflow

ローカル Herdr を操作窓口として、local shell、SSH 接続した remote host、remote Herdr 上の作業を区別します。local shell pattern では `ai-local-<name>` / `ai-local-<name>-shell<M>`、remote pattern では確認済み hostname を使う `ai-<hostname>-<name>` / `ai-<hostname>-<name>-shell<M>` を使います。

## 役割

- **ローカル Codex** は利用者との窓口であり、local shell pane の操作、remote agent への prompt、状態確認、agent 間の指示・結果の中継、承認判断、人への escalation を担う。
- **リモート Codex** は remote Herdr 経路で、確認済み hostname を含む `ai-<hostname>-<name>` tab の pane で作業する。agent 間で直接 prompt を送り合わず、ローカル Codex を経由する。
- **Herdr pane** は実際の shell process を動かす。local shell pattern は `ai-local-<name>-shell<M>`、remote pattern は `ai-<hostname>-<name>-shell<M>` を使う。local Herdr の SSH shell pane と remote Herdr の shell pane は、確認済み remote host 上で作業する。
- **利用者** は sudo、認証情報、曖昧または影響の大きい判断を引き受ける。`ai-` pane には秘密情報を入力しない。秘密情報が必要な処理は停止して利用者へ引き継ぐ。`ai-` pane に秘密を入力せず継続できる方法があると利用者が明示した場合だけ再開し、その方法がなければ workflow を止めて状況を報告する。

Codex の内部 shell から `herdr pane run`, `herdr pane read`, `herdr pane wait-output` などの Herdr 操作を呼ぶことは、shell pane を制御するために許可する。local / SSH / remote のプロジェクト command、test、build、server 起動などは、割り当てた shell pane で実行する。

## 操作経路を選ぶ

基本的な作業は local-shell / remote-shell を中心にし、作業対象と手順書に合わせて選ぶ。

1. **手順書に沿う作業:** 対象の README、runbook、手順書を確認し、その手順の shell command は必ず対応する Herdr pane から実行する。Codex 内部 shell は Herdr control command に限る。
2. **local 作業:** local machine 上で完了する作業は local-shell pattern を基本にする。手順書に SSH 接続が書かれていなければ、local-shell から SSH を開始しない。
3. **localhost 以外を対象にする作業:** Herdr を必ず使う。手順書またはユーザーの指示が SSH 接続先と手順を示す場合は SSH remote shell pattern を使う。SSH の指示がなく、対象に対応する Herdr machine profile が登録済みで remote Herdr 経路が適切な場合は、その profile を使う。local Codex が remote shell pane を直接使うなら [remote machine shell pattern](./patterns/remote-machine-shell.md)、remote Codex agent に作業を依頼するなら [remote machine agent pattern](./patterns/remote-machine-agent.md) を選ぶ。どちらの経路も指定・確認できない場合は直接実行したり SSH を試したりせず、接続経路をユーザーに確認する。
4. **remote Herdr agent pattern:** remote Herdr 上での agent 作業や複数 agent orchestration が依頼に含まれる、または作業要件に必要な場合に選ぶ。

local shell、SSH remote shell、remote machine shell は別 pattern として選び、作業中に曖昧に混在させない。local shell pane は `ai-local-<name>`、remote pane は確認済み hostname を含む `ai-<hostname>-<name>` とし、対応 shell pane は名前の末尾に `-shell<M>` を付ける。local Herdr command に `--machine` は付けず、remote Herdr を使う pattern では登録済みの `--machine <profile>` を付ける。経路の失敗を理由に別 host / 経路へ自動で切り替えない。

SSH 接続、host 照合、認証のいずれかに失敗したら remote-shell 作業を止め、失敗した接続先と内容を報告して、どう続けるかユーザーに判断を求める。別 host、別認証方法、local-shell、remote Herdr へ自動で切り替えない。ユーザーの判断が返るまで SSH に依存する作業を再開しない。

Herdr CLI を使う agent は `HERDR_ENV=1` の Herdr pane 内で動作し、実行前に現行 binary の help を確認する。bare `herdr` は TUI を起動または attach するため、CLI discovery に使わない。

## Workspace の作成・再利用

workspace は、独立して完了・レビュー・再開できる一つの成果目標に割り当てる。たとえば一つの不具合対応の調査・修正・レビューは同じ workspace にまとめる。細かな手順や作業フェーズ、Codex agent、shell pane ごとには分けない。同じ成果を main / implementer / reviewer など複数 agent で進める場合は、一つの workspace の中に agent ごとの tab を作る。

別の依頼が独立した成果を持ち、それぞれ別に完了・レビューできるなら、新しい workspace を作る。同じ依頼を中断後に再開するときは、machine と workspace ID、目的、repository / cwd、現在の状態を照合して既存 workspace を使う。label は作業内容の短い説明に使うが、似た label だけで既存 workspace を選ばない。対象や用途を特定できない場合は再利用せず、利用者に確認する。

workspace ID は Herdr server ごとに管理される。local shell と SSH remote shell の両 pattern では local Herdr の workspace を使い、SSH host 上に別の Herdr workspace は作らない。workspace は作業場所を切り替えるものではなく、各 pattern で指定した shell target を変えない。saved remote machine profile を使って remote Herdr を操作する経路では、その remote Herdr 側に workspace を用意する。workflow が local Herdr と remote Herdr の両方を使う場合は、それぞれの server に対応する workspace を一つずつ持ち、machine + workspace ID で個別に識別する。

Herdr workspace を分けても、同じ checkout のファイル変更は分離されない。独立した作業を並行し、変更範囲が重なる場合は作業を直列化するか、利用者と合意して別 worktree を使う。workspace 作成時の remote cwd は利用者の指定または確認済みの remote workspace から得る。local path から remote path を推測しない。

## Codex の起動と初回 prompt

### 起動 command

対話型 Codex は必ず `codex --no-daemon` で起動する。pane の shell prompt から直接起動する場合は `codex --no-daemon` を実行する。Herdr の `agent start --kind codex` で起動する場合は、Codex 固有の引数として `--` の後ろに `--no-daemon` を渡す。

```bash
herdr agent start <live-agent-name> --kind codex --pane <codex-pane-id> -- --no-daemon
```

remote Herdr では同じ command の前に `herdr --machine <profile>` を付ける。`--no-daemon` を `--` より前に置かず、Codex の引数として渡す。

### 初回 prompt

新しい Codex を `ai-<any>` pane で起動したら、作業を依頼する前に shell の使い方を初回 prompt で伝える。これには local Codex と remote Herdr 上の Codex の両方を含む。先に対応する `ai-<any>-shell<M>` pane を用意し、所属 tab と pane label を確認して ID を取得する。shell pane が未用意、または対象 ID を特定できない場合は Codex に作業を依頼しない。

初回 prompt には次を含める。

- tab / pane label に使った `<any>` 識別子と、担当 role が定義されている場合はその role、対象 machine / workspace、Codex の tab / pane ID
- 使用してよい shell pane の label と ID。複数ある場合は各 pane の役割も対応づける
- shell command は指定した pane に Herdr CLI 経由で送り、結果も同じ pane から読むこと。Codex 内部 shell は Herdr の control command に限ること
- 作業前に指定 pane から `hostname` と `pwd` などを確認し、利用者指定の machine / host / cwd と照合すること。不一致や接続状態が不明なら停止すること
- 秘密情報を `ai-` pane に入力しないこと、sudo や認証が必要になったら停止して利用者へ引き継ぐこと
- 初期確認が済んだら結果を報告して待ち、実作業の prompt を受けること

初回 prompt の例:

```text
あなたの識別子は <any> です。担当 role が定義されている場合は <role> です。対象は machine <machine>、workspace <workspace-id>、tab ai-<any>（tab ID: <tab-id>）、Codex pane ai-<any>（pane ID: <codex-pane-id>）です。
shell command は次の Herdr pane だけで実行してください。
- label: ai-<any>-shell1 / pane ID: <shell-pane-id>
Codex 内部 shell は Herdr control command に限り、project command は `herdr pane run` で上記 pane に送り、出力もその pane から確認してください。作業前に hostname と pwd を確認し、指定された接続先と cwd に合うか照合してください。不一致、認証要求、秘密情報の入力が必要な状態では停止して報告してください。秘密情報を ai- pane に入力してはいけません。
初期確認の結果だけを報告し、実作業の指示を待ってください。
```

この初回 prompt は shell routing の運用指示であり、Codex の内部 shell を技術的に無効化するものではない。追加制限が必要なら Codex 側の tool / permission 設定を別途確認する。既存 Codex を再利用するときも、shell pane や接続先を変更した場合、または初回 routing 指示を確認できない場合は、作業 prompt の前に初期指示を送り直す。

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

pane の分割方向を選ぶために `herdr pane layout --pane <pane-id>` を使う場合は、所属 tab と pane の label が `ai-` で始まることを確認してから実行する。layout response には同じ tab の複数 pane の情報が含まれるため、生の JSON を Codex に表示・読ませず、`jq` や Python などで対象 pane ID に一致する `rect.width` と `rect.height` だけを抽出する。ほかの pane の ID・寸法、focus 情報などは読まない。対象 pane の寸法だけに絞れない場合は layout を読まず、利用者に分割方向を確認する。

### 新規作成時だけの初期命名

Herdr の workspace 作成は初期 tab と root pane も作成するが、その場で pane label を指定できない。新しく作った対象に限り、作成レスポンスで得た ID を使って、選んだ pattern の名前へ直ちに命名してよい。local shell pattern では `ai-local-<name>`、SSH remote shell / remote machine agent pattern では `ai-<hostname>-<name>` を使う。たとえば local 作業は `ai-local-build`、remote hostname が `buildhost` の main agent は `ai-buildhost-main` にする。Codex pane を使う pattern では tab と root pane の両方に同じ名前を付け、対応 shell pane は `-shell<M>` を付ける。remote machine shell pattern では tab を `ai-<hostname>-<name>`、root shell pane を `ai-<hostname>-<name>-shell1` とし、remote Codex pane を作らない。

この例外中は、作成レスポンスの ID を rename に使うことだけを許可する。pane 内容の読み取り、shell command、prompt、focus、その他の操作は、label を確認した後に行う。既存の非 `ai-` tab / pane を `ai-` に改名して対象へ取り込んではならない。新規 split で pane label を作成時に指定できない場合も、返された pane ID の即時 rename だけを同じ例外として扱う。

### machine と ID

- local Herdr command では `--machine` を省略する。
- remote の Herdr command は、保存済み machine profile の ID または一意な label を `--machine <profile>` で指定する。TUI 上で machine を選択しても、実行中 pane の CLI routing は変わらない。
- remote command はすべて同じ `--machine <profile>` を付ける。local の ID や `--current` を remote target として使わない。
- workspace / tab / pane / live agent の ID と live agent name は Herdr server ごとに解決する。人が読む tab の座標は **machine + workspace ID + tab label** とし、実操作は一覧から取得した **machine + workspace ID + tab ID / pane ID** を使う。label が別 machine や workspace で再利用されてもよい。
- 同じ machine + workspace 内では tab label / `<any>` 識別子を重複させない。別 workspace / machine では再利用できる。
- machine profile の追加、削除、有効化、無効化や remote Herdr server の install / restart は、この skill だけを理由に行わない。接続設定がない、無効、または認証待ちなら利用者へ引き継ぐ。

## local Herdr の shell pane を使う

local shell pattern では local Codex の tab と pane を `ai-local-<name>`、対応する作業 pane を `ai-local-<name>-shell<M>` と命名する。たとえば `ai-local-build` と `ai-local-build-shell1` を使う。SSH remote shell は別 pattern として扱い、local prefix を付けた名前は local shell 作業用にする。どちらも local Herdr の workspace を使うが、project command の実行先はそれぞれの pattern で定めた machine に固定する。Codex を新しく起動した場合は、shell pane を準備・確認してから初回 routing prompt を送る。現在の Codex tab / pane に対象 label が付いていなければ、利用者が Herdr UI で準備するまで操作しない。

1. 利用者が指定した pattern に対応する shell pane を使う。local shell pattern と SSH remote shell pattern を一つの作業中に曖昧に混在させない。
2. 作業 shell pane の label と所属 tab がともに `ai-` で始まることを確認する。pane は担当 Codex の tab に属し、選んだ pattern の命名規則に合わせる。local shell pattern では `ai-local-<name>-shell<M>` とする。既存の非 `ai-` pane を rename して対象に取り込まない。
3. 作業 shell pane がなければ、確認済みの Codex pane から local `pane split` で作る。新規作成応答の ID で直ちに選んだ pattern の shell label に rename する。local shell pattern なら `ai-local-<name>-shell<M>` とする。既存の非 `ai-` pane は rename しない。
4. 初回 routing prompt で選んだ pattern、shell pane ID、許可する host、host / cwd の確認方法を指定する。Codex 内部 shell では Herdr control command だけを実行する。
5. `hostname` と `pwd` などの非変更 command を pane 経由で実行し、pattern で指定した machine / host と cwd を照合する。一致しない、または接続状態が特定できない場合は作業を止める。
6. project command は local Herdr の `herdr pane run <shell-pane-id> "<command>"` で割り当てた shell pane に送り、`pane wait-output` / `pane read` で結果を確認する。local Herdr command に `--machine` は付けない。

### Local shell pattern: `ai-local-<name>` を使う

- Codex tab と pane は `ai-local-<name>`、作業 shell pane は `ai-local-<name>-shell<M>` と命名する。例は `ai-local-main` と `ai-local-main-shell1`。
- local 作業と local machine を対象にする手順書にはこの pattern を使う。手順の project command は local shell pane だけで実行し、SSH 接続を開始せず、remote host や remote Herdr 上では command を実行しない。
- `hostname` と `pwd` を確認してから作業を始める。shell pane が SSH session に変わった、host / cwd を確認できない、または想定と異なる場合は停止する。
- SSH や remote Herdr へ自動で切り替えない。remote 作業が必要になったら、local 作業を止めて SSH remote shell または remote Herdr の pattern を選び直す。

### SSH remote shell pattern: hostname を pane 名に含める

- 確認済み hostname を含む `ai-<hostname>-<name>` を Codex tab / pane に、`ai-<hostname>-<name>-shell<M>` を作業 shell pane に使う。hostname を事前に確認できない場合は remote 作業用 pane を作る前に確認する。
- ユーザーの指示または依頼に関連する docs / runbook が SSH 接続先と手順を示している場合に限り、その host への SSH session を確立する。指示がない場合や接続先が不明な場合は SSH を開始せず、ユーザーに確認する。
- 指示された手順に従って local Herdr の shell pane から SSH session を確立する。SSH agent など秘密入力を要しない認証方法を使い、秘密情報を `ai-` pane に入力しない。
- 接続後に `hostname` と `pwd` で remote host と cwd を照合する。project command は確認済み SSH session を通じて remote host 上だけで実行する。local machine 上で代わりに実行しない。
- SSH 接続、認証、接続先照合に失敗したら停止し、host とエラー内容を報告してユーザーに続行方法の判断を求める。別 host / 認証方法を試したり、local shell に fallback したりしない。判断があるまで SSH に依存する作業を再開しない。
- disconnect や再認証が発生した場合も、ユーザーへ報告して判断を待つ。再開が決まった場合は接続先と shell history の安全性を確認し、`hostname` / `pwd` を再確認する。安全性を確認できない場合は新しい SSH shell pane を使う。

どちらの pattern でも一覧は許可 fields に絞り、非 `ai-` pane は参照・操作しない。

## remote Herdr 経路の開始手順

以下は remote Herdr machine profile を使う経路に適用する。local machine または SSH remote host での作業では、上の該当する local Herdr shell pattern を使う。remote machine shell pattern は local Codex が登録済み profile を通じて shell pane を直接操作し、remote machine agent pattern は remote Herdr 上で Codex agent を起動する。

### 1. Herdr と対象 machine を確認する

Herdr を操作する前に、現在の agent が Herdr pane 内にいて `HERDR_ENV=1` であることを確認する。満たさなければ操作を止め、Herdr pane で実行していないことを説明する。Herdr binary の `herdr --help` と必要な command group の help を現行 syntax の根拠にする。bare `herdr` は TUI を起動または attach するため、CLI discovery に使わない。

- `HERDR_ENV=1` は Herdr skill が pane 内の agent であることを確認するために使う。この環境では zsh 設定 [herdr.zsh](../../../home/.config/zsh/herdr.zsh) が設定する。
- この環境から Herdr TUI 自体を起動・attach するときは、その起動 command に限り `unset HERDR_ENV` を実行する。設定を残すと Herdr の nested 起動と誤認されることがある。Herdr pane 内で control command を使うときは `HERDR_ENV` を解除しない。
- 新規 agent / shell pane の environment には `HERDR_ENV=1` を渡す。zsh 全体の設定はこの workflow から変更しない。

remote machine は利用者が指定した profile を使う。指定がなければ `herdr machine list --json` から profile ID、label、enabled state だけを抽出して候補を確認し、接続先を一意に判断できないときは利用者に選んでもらう。必要な項目だけに絞れない場合は一覧を読まず、profile の指定を利用者に求める。saved profile の接続状態は `herdr machine status <profile> --json` で確認する。remote command の API forwarding には両端の対応と稼働中かつ互換性のある remote server が必要である。失敗時に local へ誤 routing せず、状態を報告する。

### 2. remote machine 上の workspace を選ぶ

上記の作業単位ルールに従い、同じ machine 上で同じ work unit の workspace がある場合は machine + workspace ID、目的、repository / cwd、状態を確認して再利用する。独立した作業単位には新しい remote workspace を作る。remote cwd は利用者の指定または確認済みの remote workspace から得る。local path から remote path を推測せず、対象 repository や cwd を一意に決められない場合は利用者に確認する。

### remote machine shell pattern: local Codex が shell pane を直接使う

- 対象 Herdr machine profile が事前登録済みであることを確認する。未登録や接続失敗の場合は作業を止め、状況を報告してユーザーの判断を待つ。profile を登録したり SSH に切り替えたりしない。
- remote workspace に `ai-<hostname>-<name>` tab を用意する。root shell pane は `ai-<hostname>-<name>-shell1` とし、local Codex 用の remote Codex pane は作らない。workspace 作成直後の tab / root pane は、上記の初期命名例外を使ってそれぞれ別の label にする。
- local Codex はすべての remote Herdr control command に `herdr --machine <profile>` を付け、remote workspace と pane ID を使う。project command は `herdr --machine <profile> pane run <shell-pane-id> "<command>"` で remote shell pane に送り、`pane wait-output` / `pane read` で結果を確認する。
- project command の前に shell pane から `hostname` と `pwd` を確認し、依頼された remote machine と cwd に一致することを照合する。一致しない場合や認証・秘密情報を求められた場合は停止して報告し、ユーザーの判断を待つ。
- local Codex の内部 shell は Herdr control command に限る。この pattern では remote Codex を起動せず、SSH session も作らない。

### remote machine agent pattern: agent tab と shell pane を用意する

各 Codex agent は専用 tab を一つ使い、tab の root pane で起動する。remote hostname は pane を作る前に確認する。確認できない場合は利用者に尋ねる。命名は次の通り。

| 用途 | label |
| --- | --- |
| role 名を使う例: main / implementer / reviewer | `ai-<hostname>-main`, `ai-<hostname>-implementer`, `ai-<hostname>-reviewer` |
| 作業・目的名を使う例 | `ai-<hostname>-build`, `ai-<hostname>-incident-482` |
| 対応する agent の shell pane | `ai-<hostname>-<name>-shell<M>` |

一つの tab に Codex pane は一つだけ置き、Codex pane label は tab label と同じにする。pane 名には接続先で確認した hostname を含め、hostname の後ろに role、作業名、目的などの識別子を置く。shell pane は同じ名前に `-shell<M>` を付け、agent ごとに `shell1`, `shell2`, ... と採番する。Herdr machine profile 名ではなく、実際の remote hostname を使う。main agent は主に計画・統合・レビュー、追加 agent は実装などの担当を持つが、その役割を必ず label に含める必要はない。

新規 workspace を作る場合は、workspace 作成レスポンスから workspace / tab / pane ID を取得し、上記の初期命名例外を使って最初の tab と root pane を命名する。既存 workspace に追加する tab は選んだ識別子で `--label ai-<any>` を指定し、返された root pane も同じ `ai-<any>` に rename する。各 agent pane から shell pane を split し、返された ID で `ai-<any>-shell<M>` に rename する。作成・split は `--no-focus` を使い、利用者の focus を維持する。

remote command の形は `herdr --machine <profile> ...` とする。local target では prefix を省略する。新しい workspace は task label と確認済み remote cwd を指定して作り、作成応答の JSON から ID を得る。

split 前に、上記の `ai-` 対象確認と layout 情報の絞り込みを行ったうえで対象 pane の寸法を確認し、幅が広ければ `right`、狭い・縦長なら `down` を選ぶ。layout 情報を安全に絞り込めない場合は利用者に分割方向を確認する。次の例は `right` を使う場合である。

```bash
herdr --machine <profile> workspace create \
  --cwd <remote-cwd> --label <task-label> --env HERDR_ENV=1 --no-focus
herdr --machine <profile> tab rename <returned-tab-id> ai-<any>
herdr --machine <profile> pane rename <returned-pane-id> ai-<any>
herdr --machine <profile> pane split <agent-pane-id> \
  --direction right --cwd <remote-cwd> --env HERDR_ENV=1 --no-focus
herdr --machine <profile> pane rename <returned-shell-pane-id> ai-<any>-shell1
herdr --machine <profile> agent start <live-agent-name> \
  --kind codex --pane <agent-pane-id> -- --no-daemon
herdr --machine <profile> agent prompt <live-agent-name> \
  "<bootstrap prompt: identifier <any>, assignment, optional role, target IDs, ai-<any>-shell1 pane ID, shell-routing rules, host/cwd check, then wait>" \
  --wait --timeout 120000
herdr --machine <profile> agent prompt <live-agent-name> \
  "<task prompt>" --wait --timeout 120000
```

上記の `<...>` は、対象 machine の実際の profile / path / ID / prompt に置き換える。例をそのまま入力しない。

追加 agent 用の tab は `tab create --workspace <workspace-id> --label ai-<any> --cwd <remote-cwd> --env HERDR_ENV=1 --no-focus` で作る。作成応答の root pane を直ちに同じ `ai-<any>` に rename し、shell pane を用意して ID を得てから agent を起動する。起動後、作業 prompt より先に初回 prompt で担当範囲、対象 ID、shell pane の label / ID、shell routing を指示し、初期確認を待つ。remote agent 自身が shell pane を操作するときは、その remote server の pane ID を使った `herdr pane run <shell-pane-id> "<project command>"` と `herdr pane read <shell-pane-id>` などを使う。

Herdr の `agent start` に渡す live agent name は tab label と別の値である。live name は server 内で一意な短い名前を付け、返却 ID も記録する。たとえば tab label が `ai-buildhost-main` でも live name は workspace ID と role を使った `ai-w7-main` にできる。最大 32 文字などの現行制約を `herdr agent` help で確認する。

Codex は既存の ai tab / pane だけを再利用する。同じ作業単位の workspace ID と用途を確認できず、作業中の pane と競合する場合は既存 agent を乗っ取らず、利用者へ確認する。`agent start` は Herdr が認識できる idle な shell pane に対して行い、起動後に Herdr の agent 状態を確認してから prompt を送る。起動が `agent_not_ready` で返った場合は `agent read` などで状態を調べ、idle になる前に prompt を送らない。

### 4. remote agent を指揮する

remote agent への prompt と応答の収集には `herdr --machine <profile> agent prompt/read/wait` を使う。prompt には少なくとも担当範囲・作業目的、remote cwd、対象 shell pane ID、内部 shell の使用制限、完了時に返す情報を含める。agent role が定義されている場合はそれも伝える。

remote agent には次を伝える。

- Herdr CLI は pane と agent を制御するために使う。
- プロジェクトの shell command は Codex pane と同じ `<any>` 識別子を持つ `ai-<any>-shell<M>` pane に `pane run` などで送り、その pane から出力を読む。
- agent 自身の Codex shell から、Herdr CLI 以外の作業 command を実行しない。
- ほかの Codex agent に直接 prompt を送らない。計画や結果はローカル Codex に返し、ローカル Codex が次の agent に中継する。
- sudo、認証情報、削除や影響の大きい変更、依頼の範囲外の判断では停止し、必要な判断をローカル Codex に返す。

この shell routing は skill と prompt による運用規則であり、Herdr CLI や Codex が内部 shell の使用を技術的に遮断するものではない。内部 shell の使用自体を強制的に禁止する必要がある場合、Codex 側の tool / permission 制限を別途確認・設定できるまで実作業を始めない。

command が shell pane に受理されたことは、処理が完了したことを意味しない。`pane wait-output` / `pane read` で状態と結果を確認し、次の command を送る。`agent prompt --wait` の timeout や `agent_prompt_stalled` は prompt が未送信だった証拠ではない。agent の状態と出力を確認するまでは prompt を再送しない。

### 5. 承認と人への引き継ぎ

ローカル Codex は remote agent の blocked UI を読む。依頼された作業の範囲内で、影響が限定され判断が明確な通常の approval は、ローカル Codex が応答してよい。Codex 自身の approval dialog に prompt を重ねず、状態と dialog を確認してから、`agent send-keys` で表示された UI に応答する。dialog の選択肢や必要な key を推測しない。

次の場合は自動で応答せず、利用者へ説明して判断を仰ぐ。

- sudo / privileged operation を開始する必要がある。
- password、token、private key などの秘密情報が必要である。
- 削除、不可逆な変更、影響範囲の広い操作、外部への副作用がある。
- 表示された要求が曖昧、依頼範囲外、または安全に判断できない。

sudo などの command は送る前に利用者へ目的と影響を示して許可を求める。Codex は password、token、private key などの秘密情報を `ai-` pane に入力せず、利用者にもその pane への入力を依頼しない。秘密情報が必要になったら remote agent の作業を止めて利用者へ引き継ぐ。`ai-` pane に秘密を入力せず継続できる方法があると利用者が明示した場合だけ再開し、その方法がなければ workflow を止めて状況を報告する。Codex は非 `ai-` pane をそのために参照・操作せず、秘密情報を prompt、`pane send-text`、command argument、ログ、結果報告にも含めない。

`blocked` は approval または質問 UI を Herdr が認識した状態である。blocked の agent に `agent prompt` を送ると拒否される。まず `agent read` で内容を確認し、通常の delegated approval はローカルから `herdr --machine <profile> agent send-keys <agent-or-pane-id> <key>` で返し、人の判断が必要なら停止して引き継ぐ。利用者に `ai-` pane で非秘密の入力を依頼する場合は、machine、workspace ID、tab / pane label と ID、求める操作を明示する。秘密情報が必要な入力は `ai-` pane では行わず、前述の手順で引き継ぐ。

### 6. workflow パターンを選ぶ

基本的な作業では local-shell / remote-shell を中心に、対象に合わせて経路を選ぶ。作業内容が local machine 上で完了するなら [local shell](./patterns/local-shell.md) を使う。remote host が必要で、ユーザーの指示または依頼に関連する docs / runbook が SSH の接続先と手順を示している場合は [SSH remote shell](./patterns/ssh-remote-shell.md) を使う。SSH の指示がなく、対象に対応する Herdr machine profile が登録済みで適切なら、local Codex が shell pane を直接使う場合は [remote machine shell](./patterns/remote-machine-shell.md)、remote Codex agent に作業を依頼する場合は [remote machine agent](./patterns/remote-machine-agent.md) を使う。どの経路も確認できない場合は、直接実行したり SSH を試したりせず、接続経路をユーザーに確認する。

- [local shell](./patterns/local-shell.md): 基本の local 作業。`ai-local-<name>` pane を使い、SSH せずに作業する。
- [SSH remote shell](./patterns/ssh-remote-shell.md): 指示された SSH 手順で接続し、`ai-<hostname>-<name>` pane を使って remote host 上で作業する。
- [remote machine shell](./patterns/remote-machine-shell.md): 登録済み Herdr machine profile を使い、local Codex が remote Herdr の shell pane を直接操作する。
- [Remote machine agent](./patterns/remote-machine-agent.md): SSH の指示がなく、対象 remote Herdr profile が設定済みの場合など、remote machine 上の agent を使う作業に選ぶ。

SSH の接続、認証、host 照合に失敗した場合は状況を報告してユーザーの判断を待つ。自動で別の host / 経路へ切り替えない。複数 agent は別 tab に置き、agent 間の指示・結果は local Codex が中継する。変更範囲が重なる並行作業は直列化し、別 worktree が必要なら利用者と合意する。

### 7. 完了と失敗時

完了した workflow の workspace、tab、pane、Herdr server は自動で閉じず、利用者が結果を確認して再開できるよう残す。最後に machine、workspace ID、agent/tab/pane の状態、作業結果、未完了事項、人の追加操作を報告する。

- SSH 接続・認証・host 照合の失敗は上記の SSH remote shell 手順に従い、状況を報告してユーザーの判断を待つ。その他の Herdr remote mutation は失敗や timeout 後も未適用と決めつけず、現在状態を確認してから再試行を判断する。
- agent が `unknown`、blocked の理由が不明、shell の実行結果が読めない場合は成功扱いにせず、状況を報告して止める。
- machine authentication が必要なら利用者へ引き継ぐ。利用者の代わりに SSH 認証を完了したり、remote server を更新・再起動したりしない。
- 対象が意図しない machine / workspace / tab に解決された場合は直ちに停止し、別 target に再送しない。
- workflow 完了後の pane / workspace の close、server stop、agent 終了は利用者から明示された場合だけ行う。

## 参照資料

採用した仕様、固定 commit、設計理由は [SPEC.md](./SPEC.md) に記録する。外部 Herdr repository は実行時依存ではない。
