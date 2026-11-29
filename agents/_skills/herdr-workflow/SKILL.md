---
name: herdr-workflow
description: Coordinate local and remote work through Herdr using named ai- panes and matching shell panes, which may run local shells or SSH sessions.
---

# Herdr workflow

ローカル Herdr を窓口として、共通の `ai-<any>` / `ai-<any>-shell<M>` 命名で local / remote の作業を行う。shell pane は local shell として使うことも、SSH 接続後の remote shell として使うこともできる。remote Herdr 上の Codex agent を使う複数 agent workflow にも適用する。

## 役割

- **ローカル Codex** は利用者との窓口であり、local shell pane の操作、remote agent への prompt、状態確認、agent 間の指示・結果の中継、承認判断、人への escalation を担う。
- **リモート Codex** は remote Herdr 経路で、割り当てられた `ai-<any>` tab の pane で作業する。agent 間で直接 prompt を送り合わず、ローカル Codex を経由する。
- **Herdr pane** は実際の shell process を動かす。agent ごとの作業 command は `ai-<any>-shell<M>` pane で実行する。local Herdr ではこの pane が local shell または SSH session になり、remote Herdr では remote shell になる。
- **利用者** は sudo、認証情報、曖昧または影響の大きい判断を引き受ける。`ai-` pane には秘密情報を入力しない。秘密情報が必要な処理は停止して利用者へ引き継ぐ。`ai-` pane に秘密を入力せず継続できる方法があると利用者が明示した場合だけ再開し、その方法がなければ workflow を止めて状況を報告する。

Codex の内部 shell から `herdr pane run`, `herdr pane read`, `herdr pane wait-output` などの Herdr 操作を呼ぶことは、shell pane を制御するために許可する。local / SSH / remote のプロジェクト command、test、build、server 起動などは、割り当てた shell pane で実行する。

## 操作経路を選ぶ

- **local Herdr 経路:** local Codex を `ai-<any>` tab / pane で動かし、同じ tab 内の `ai-<any>-shell<M>` pane を使う。shell pane は local shell のままでも、SSH 接続後の remote shell としても使える。
- **remote Herdr 経路:** 保存済み machine profile を使って remote Herdr を操作し、remote Codex とそれぞれの `ai-<any>` / `ai-<any>-shell<M>` pane を指揮する。

利用者が指定した local / remote の経路と shell target を使う。local 作業では `--machine` を省略し、remote Herdr を指定された作業では `--machine <profile>` を付ける。経路の失敗を理由に別経路へ自動で切り替えたり、接続先が不明な shell pane を選んだりしない。shell target が local か SSH か判断できない場合は利用者に確認する。

どちらの経路でも、Herdr CLI を使う agent は `HERDR_ENV=1` の Herdr pane 内で動作し、実行前に現行 binary の help を確認する。bare `herdr` は TUI を起動または attach するため、CLI discovery に使わない。

## Workspace の作成・再利用

workspace は、独立して完了・レビュー・再開できる一つの成果目標に割り当てる。たとえば一つの不具合対応の調査・修正・レビューは同じ workspace にまとめる。細かな手順や作業フェーズ、Codex agent、shell pane ごとには分けない。同じ成果を main / implementer / reviewer など複数 agent で進める場合は、一つの workspace の中に agent ごとの tab を作る。

別の依頼が独立した成果を持ち、それぞれ別に完了・レビューできるなら、新しい workspace を作る。同じ依頼を中断後に再開するときは、machine と workspace ID、目的、repository / cwd、現在の状態を照合して既存 workspace を使う。label は作業内容の短い説明に使うが、似た label だけで既存 workspace を選ばない。対象や用途を特定できない場合は再利用せず、利用者に確認する。

workspace ID は Herdr server ごとに管理される。local shell や SSH shell の経路では、SSH 接続先にかかわらず local Herdr の workspace を使い、SSH host 上に別の Herdr workspace は作らない。saved remote machine profile を使って remote Herdr を操作する経路では、その remote Herdr 側に workspace を用意する。workflow が local Herdr と remote Herdr の両方を使う場合は、それぞれの server に対応する workspace を一つずつ持ち、machine + workspace ID で個別に識別する。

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

tab label と、その tab で Codex を起動する pane label は同じ `ai-<any>` にする。`<any>` は用途を見分ける短い任意の識別子で、担当 role に限らない。`main`、`implementer` のような role 名のほか、`build`、`incident-482` のような作業名・目的名を使える。agent の通し番号だけを必須の命名形式にはしない。作業 shell pane は同じ識別子を引き継ぐ `ai-<any>-shell<M>` とし、番号は識別子ごとに `shell1`, `shell2`, ... と付ける。たとえば `ai-main` の shell pane は `ai-main-shell1`、`ai-build` の shell pane は `ai-build-shell1`。

同じ machine + workspace 内では `<any>` の値を重複させない。同じ role や目的の agent を複数置く場合は、`ai-test-api` / `ai-test-ui` のように担当範囲を区別できる識別子にする。machine 名は tab / pane label に含めず、対象は machine + workspace ID + tab / pane ID で特定する。local / remote のどちらでも同じ規則を使う。

### `ai-` の確認

Codex が既存の tab または pane を操作する前に、対象 pane 自身と所属 tab の label が**両方とも** `ai-` で始まることを確認する。どちらか一方でも `ai-` で始まらない tab / pane は Codex の操作対象にせず、その pane の内容や状態を参照しない。具体的には、terminal 内容・output・cwd・実行中 process の取得や確認、read、focus、入力、shell 実行、rename、move、close を行わない。

対象を探すための一覧から確認できる項目は、次に限る。

- workspace: workspace ID と label
- tab: tab ID、workspace ID、label
- pane: pane ID、workspace ID、tab ID、label

Herdr の workspace / tab / pane 一覧には、focus、件数、cwd、agent 状態、session 情報、tokens など許可項目以外の metadata も含まれ得る。生の一覧出力を Codex に表示・読ませず、`jq` や Python などで許可した fields だけに絞ってから確認する。絞り込みができない場合は一覧を読まずに止め、利用者に対象を特定してもらう。一覧 metadata は `ai-` 対象を選別するためだけに使い、非 `ai-` pane の内容・状態を調べたり、その pane を報告対象として取り上げたりしない。label は許可対象の判定と表示用であり、ID の代わりに使わない。Herdr CLI 自体は `ai-` prefix を強制しないため、各操作前の確認を省略しない。

### 新規作成時だけの初期命名

Herdr の workspace 作成は初期 tab と root pane も作成するが、その場で pane label を指定できない。新しく作った対象に限り、作成レスポンスで得た ID を使って、選んだ識別子の `ai-<any>` へ直ちに命名してよい。main agent で始める場合は次の通り。

1. 初期 tab を `ai-main` に rename する。
2. root pane を `ai-main` に rename する。
3. 両方の label が `ai-` で始まることを確認する。

この例外中は、作成レスポンスの ID を rename に使うことだけを許可する。pane 内容の読み取り、shell command、prompt、focus、その他の操作は、label を確認した後に行う。既存の非 `ai-` tab / pane を `ai-` に改名して対象へ取り込んではならない。新規 split で pane label を作成時に指定できない場合も、返された pane ID の即時 rename だけを同じ例外として扱う。

### machine と ID

- local Herdr command では `--machine` を省略する。
- remote の Herdr command は、保存済み machine profile の ID または一意な label を `--machine <profile>` で指定する。TUI 上で machine を選択しても、実行中 pane の CLI routing は変わらない。
- remote command はすべて同じ `--machine <profile>` を付ける。local の ID や `--current` を remote target として使わない。
- workspace / tab / pane / live agent の ID と live agent name は Herdr server ごとに解決する。人が読む tab の座標は **machine + workspace ID + tab label** とし、実操作は一覧から取得した **machine + workspace ID + tab ID / pane ID** を使う。label が別 machine や workspace で再利用されてもよい。
- 同じ machine + workspace 内では tab label / `<any>` 識別子を重複させない。別 workspace / machine では再利用できる。
- machine profile の追加、削除、有効化、無効化や remote Herdr server の install / restart は、この skill だけを理由に行わない。接続設定がない、無効、または認証待ちなら利用者へ引き継ぐ。

## local Herdr の作業 shell を使う

local Codex は `ai-<any>` tab の同名 pane で動き、作業 command は同じ tab の `ai-<any>-shell<M>` pane に送る。main agent なら `ai-main` と `ai-main-shell1` を使う。workspace は上記の作業単位のルールに従い、local shell と SSH の作業では local Herdr の workspace を使う。Codex を新しく起動した場合は、shell pane を準備・確認してから上記の初回 prompt を送る。現在の Codex tab / pane にこの label が付いていなければ、利用者が Herdr UI で準備するまで対象を操作しない。SSH 用の別 prefix / tab は作らず、shell pane が local shell か SSH 接続中かで実行先を扱い分ける。

1. 利用者が local shell か SSH 接続中の remote shell かを指定する。どちらを操作するか判断できなければ確認する。
2. 作業 shell pane の label と所属 tab がともに `ai-` で始まることを確認する。pane は担当 agent の tab に属し、命名は `ai-<any>-shell<M>` にする。Codex は既存の非 `ai-` pane を rename して対象に取り込まない。
3. 作業 shell pane がなければ、確認済みの `ai-<any>` pane から local `pane split` で作る。新規作成応答で返された ID を使い、直ちに `ai-<any>-shell<M>` に rename する。既存の非 `ai-` pane は rename しない。
4. local shell なら利用者が指定した local machine / workspace / cwd と照合する。SSH 作業なら利用者が shell pane で `ssh <host>` を実行または開始し、接続先 host を明示する。SSH agent など秘密入力を要しない認証方法を使う。秘密情報が必要な prompt が出たらそこで停止し、Codex の操作を中断して利用者へ引き継ぐ。安全な認証方法を用意できない場合は workflow を止める。
5. label を確認した後で pane output を読み、作業開始前に `hostname` と `pwd` などの非変更 command を pane 経由で実行する。結果を利用者が指定した machine / host と cwd に照合し、一致を確認できなければ作業を止める。
6. local / SSH の project command は local Herdr の `herdr pane run <shell-pane-id> "<command>"` で対象 shell pane に送り、`pane wait-output` / `pane read` で結果を確認する。`--machine` は付けず、Codex 内部 shell から project command を実行しない。
7. SSH disconnect、再認証要求、unexpected prompt、接続先不一致が起きたら直ちに停止する。再認証時は利用者が Codex の操作を中断し、秘密情報を `ai-` pane に入力せずに認証する。再接続後は利用者が同じ shell pane の接続先と履歴を確認し、履歴に秘密情報が残っていない場合に限り対象を再提示する。安全性を確認できない場合は新しい shell pane を用意するまで再開しない。

この経路でも操作対象は既存の `ai-` prefix ルールに従う。一覧は許可 fields に絞り、非 `ai-` pane は参照・操作しない。

## remote Herdr 経路の開始手順

以下の手順は remote Herdr 経路だけに適用する。local shell / SSH 作業では、上の local Herdr shell 手順を使う。

### 1. Herdr と対象 machine を確認する

Herdr を操作する前に、現在の agent が Herdr pane 内にいて `HERDR_ENV=1` であることを確認する。満たさなければ操作を止め、Herdr pane で実行していないことを説明する。Herdr binary の `herdr --help` と必要な command group の help を現行 syntax の根拠にする。bare `herdr` は TUI を起動または attach するため、CLI discovery に使わない。

- `HERDR_ENV=1` は Herdr skill が pane 内の agent であることを確認するために使う。この環境では zsh 設定 [herdr.zsh](../../../home/.config/zsh/herdr.zsh) が設定する。
- この環境から Herdr TUI 自体を起動・attach するときは、その起動 command に限り `unset HERDR_ENV` を実行する。設定を残すと Herdr の nested 起動と誤認されることがある。Herdr pane 内で control command を使うときは `HERDR_ENV` を解除しない。
- 新規 agent / shell pane の environment には `HERDR_ENV=1` を渡す。zsh 全体の設定はこの workflow から変更しない。

remote machine は利用者が指定した profile を使う。指定がなければ `herdr machine list` から候補を確認し、接続先を一意に判断できないときは利用者に選んでもらう。saved profile の接続状態は `herdr machine status <profile> --json` で確認する。remote command の API forwarding には両端の対応と稼働中かつ互換性のある remote server が必要である。失敗時に local へ誤 routing せず、状態を報告する。

### 2. remote machine 上の workspace を選ぶ

上記の作業単位ルールに従い、同じ machine 上で同じ work unit の workspace がある場合は machine + workspace ID、目的、repository / cwd、状態を確認して再利用する。独立した作業単位には新しい remote workspace を作る。remote cwd は利用者の指定または確認済みの remote workspace から得る。local path から remote path を推測せず、対象 repository や cwd を一意に決められない場合は利用者に確認する。

### 3. agent tab と shell pane を用意する

各 Codex agent は専用 tab を一つ使い、tab の root pane で起動する。命名は次の通り。

| 用途 | label |
| --- | --- |
| role 名を使う例: main / implementer / reviewer | `ai-main`, `ai-implementer`, `ai-reviewer` |
| 作業・目的名を使う例 | `ai-build`, `ai-incident-482` |
| 対応する agent の shell pane | `ai-<any>-shell<M>` |

一つの tab に Codex pane は一つだけ置き、Codex pane label は tab label と同じにする。`<any>` は role 名でも、作業名・目的名などの任意の識別子でもよい。shell pane は同じ識別子を使い、agent ごとに `shell1`, `shell2`, ... と採番する。machine 名は tab / pane label に入れない。main agent は主に計画・統合・レビュー、追加 agent は実装などの担当を持つが、その役割を必ず label に含める必要はない。

新規 workspace を作る場合は、workspace 作成レスポンスから workspace / tab / pane ID を取得し、上記の初期命名例外を使って最初の tab と root pane を命名する。既存 workspace に追加する tab は選んだ識別子で `--label ai-<any>` を指定し、返された root pane も同じ `ai-<any>` に rename する。各 agent pane から shell pane を split し、返された ID で `ai-<any>-shell<M>` に rename する。作成・split は `--no-focus` を使い、利用者の focus を維持する。

remote command の形は `herdr --machine <profile> ...` とする。local target では prefix を省略する。新しい workspace は task label と確認済み remote cwd を指定して作り、作成応答の JSON から ID を得る。

split 前に対象 pane の layout を確認し、幅が広ければ `right`、狭い・縦長なら `down` を選ぶ。次の例は `right` を使う場合である。

```bash
herdr --machine <profile> workspace create \
  --cwd <remote-cwd> --label <task-label> --env HERDR_ENV=1 --no-focus
herdr --machine <profile> tab rename <returned-tab-id> ai-<any>
herdr --machine <profile> pane rename <returned-pane-id> ai-<any>
herdr --machine <profile> pane split <agent-pane-id> \
  --direction right --cwd <remote-cwd> --env HERDR_ENV=1 --no-focus
herdr --machine <profile> pane rename <returned-shell-pane-id> ai-<any>-shell1
herdr --machine <profile> agent start ai-<workspace-id>-<any> \
  --kind codex --pane <agent-pane-id> -- --no-daemon
herdr --machine <profile> agent prompt ai-<workspace-id>-<any> \
  "<bootstrap prompt: identifier <any>, assignment, optional role, target IDs, ai-<any>-shell1 pane ID, shell-routing rules, host/cwd check, then wait>" \
  --wait --timeout 120000
herdr --machine <profile> agent prompt ai-<workspace-id>-<any> \
  "<task prompt>" --wait --timeout 120000
```

上記の `<...>` は、対象 machine の実際の profile / path / ID / prompt に置き換える。例をそのまま入力しない。

追加 agent 用の tab は `tab create --workspace <workspace-id> --label ai-<any> --cwd <remote-cwd> --env HERDR_ENV=1 --no-focus` で作る。作成応答の root pane を直ちに同じ `ai-<any>` に rename し、shell pane を用意して ID を得てから agent を起動する。起動後、作業 prompt より先に初回 prompt で担当範囲、対象 ID、shell pane の label / ID、shell routing を指示し、初期確認を待つ。remote agent 自身が shell pane を操作するときは、その remote server の pane ID を使った `herdr pane run <shell-pane-id> "<project command>"` と `herdr pane read <shell-pane-id>` などを使う。

Herdr の `agent start` に渡す live agent name は tab label と別の値である。live name は server 内で一意でなければならないため、workspace ID と tab label の `<any>` 識別子を含む短い名前（例: workspace が `w7` で tab label が `ai-build` なら `ai-w7-build`）を付け、返却 ID も記録する。最大 32 文字などの現行制約を `herdr agent` help で確認する。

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

- **単独 agent:** `ai-main` が計画と実作業を行う。小さく明確な remote task の基本形。
- **main / worker の review-fix loop:** `ai-main` が計画とレビュー、`ai-implementer` が実装と修正を担当する。ローカル Codex が各 prompt と結果を中継する。初期の multi-agent default。
- **fan-out / fan-in:** `ai-main` が分解・統合し、`ai-api`, `ai-docs` など担当を表す追加 agent が独立した範囲を並列に進める。同じ checkout 上で同じファイルを同時に変更しない。重なる場合は直列化するか、利用者と合意して worktree を分ける。
- **実装 + 独立 review:** `ai-implementer` が実装し、`ai-reviewer` は read-only でレビューする。指摘はローカル Codex 経由で戻し、reviewer 自身は修正しない。

複数 agent を使う場合も各 agent は別 tab を持つ。役割や変更範囲が曖昧になったら作業を止めて再分割する。別 worktree の作成・削除は repository と Git state を変えるため、利用者の依頼または合意なしに行わない。

### 7. 完了と失敗時

完了した workflow の workspace、tab、pane、Herdr server は自動で閉じず、利用者が結果を確認して再開できるよう残す。最後に machine、workspace ID、agent/tab/pane の状態、作業結果、未完了事項、人の追加操作を報告する。

- connection failure や timeout のあと、remote mutation が適用されていないと決めつけない。remote の現在状態を確認してから再試行する。
- agent が `unknown`、blocked の理由が不明、shell の実行結果が読めない場合は成功扱いにせず、状況を報告して止める。
- machine authentication が必要なら利用者へ引き継ぐ。利用者の代わりに SSH 認証を完了したり、remote server を更新・再起動したりしない。
- 対象が意図しない machine / workspace / tab に解決された場合は直ちに停止し、別 target に再送しない。
- workflow 完了後の pane / workspace の close、server stop、agent 終了は利用者から明示された場合だけ行う。

## 参照資料

採用した仕様、固定 commit、設計理由は [SPEC.md](./SPEC.md) に記録する。外部 Herdr repository は実行時依存ではない。
