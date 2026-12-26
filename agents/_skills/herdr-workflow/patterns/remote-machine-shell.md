# Remote machine shell での単独作業

## 適用場面

対象 machine が Herdr machine profile として事前登録されており、local Codex が remote Herdr の shell pane を直接使って作業する pattern です。local Codex が `herdr --machine <profile>` で remote Herdr を操作し、project command はその remote Herdr が管理する shell pane で実行します。この pattern では SSH session も remote Codex agent も起動しません。SSH remote shell は指示された SSH 手順で接続する経路であり、この pattern は登録済み Herdr machine profile を通じて remote machine に接続する点が異なります。

図と pane label の `<hostname>` は接続先で確認した実際の hostname に置き換えます。remote Herdr の workspace 内に `ai-<hostname>-<name>` tab と `ai-<hostname>-<name>-shell<M>` pane を用意します。tab label は作業を識別し、shell pane label は実行先を識別します。local Codex 用の remote agent pane は作りません。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Codex as Local Codex
    participant CLI as Herdr CLI (--machine profile)
    participant Herdr as Remote Herdr
    participant Shell as ai-hostname-task-shell1
    participant Host as 登録済み remote machine

    Human->>Codex: remote task、対象 host、登録済み profile を指定
    Codex->>CLI: profile と現行 CLI help を確認
    CLI->>Herdr: --machine profile で remote Herdr に接続
    Herdr-->>CLI: 対象 machine と Herdr server の情報
    Codex->>CLI: workspace / tab / remote shell pane を確認・準備
    CLI->>Herdr: ai-hostname-task tab と shell pane を用意
    Herdr->>Shell: remote shell を開始

    Codex->>CLI: hostname / pwd の確認 command
    CLI->>Herdr: pane run
    Herdr->>Shell: 確認 command を実行
    Shell->>Host: remote machine 上で確認
    Host-->>Shell: hostname、cwd、output
    Shell-->>Herdr: pane output
    Herdr-->>CLI: pane 状態と output
    CLI-->>Codex: 接続先と cwd の確認結果
    Note over Codex,Host: 指定した machine と hostname / cwd の一致を確認してから作業

    loop remote 作業と結果確認
        Codex->>CLI: project command を shell pane に送信
        CLI->>Herdr: pane run
        Herdr->>Shell: remote machine 上で command を実行
        Shell->>Host: project command
        Host-->>Shell: output または入力待ち
        Shell-->>Herdr: pane output
        Herdr-->>CLI: pane 状態と output
        CLI-->>Codex: command 状態と結果
    end

    opt profile / 接続の失敗、host 不一致、秘密情報の要求
        Codex-->>Human: 作業を止め、状況と必要な判断を報告
        Note over Codex,Host: SSH へ切り替えず、ユーザーの判断を待つ
    end

    Codex-->>Human: remote 作業の結果と残作業を報告
```

## 運用

- 対象の Herdr machine profile が事前登録済みであることを確認します。新しい profile を勝手に登録したり、未登録時に SSH へ切り替えたりしません。
- `herdr --machine <profile>` を使って remote Herdr の workspace、tab、pane を操作します。使用前に現行 CLI binary の help を確認します。
- local Codex は依頼された task に合う remote workspace / tab / shell pane を自動で再利用または作成します。安全に再利用できる対象がなければ profile が示す remote Herdr に新規 workspace と task tab / root shell pane を作り、名前や配置の選択をユーザーに求めません。
- remote Herdr 内に `ai-<hostname>-<name>` tab と `ai-<hostname>-<name>-shell<M>` pane を使います。hostname は対象 machine の実 hostname にし、`hostname` と `pwd` で project command 実行前に対象を照合します。
- 新しい対象の hostname が未検証なら、作成応答の ID を使って tab / root pane を `ai-remote-bootstrap-<name>` にし、`hostname` / `pwd` を確認後に final label へ rename します。既存 pane は rename しません。
- remote Herdr の shell pane に project command を送り、同じ pane の output から実行状態と結果を確認します。local Codex の内部 shell は Herdr control command に限ります。
- profile の未登録・接続失敗、host / cwd の不一致、認証や秘密情報の要求があった場合は停止して状況を報告し、ユーザーの判断を待ちます。自動で SSH、別 profile、別 host に切り替えません。秘密情報を `ai-` pane に入力しません。
- remote Codex agent を起動して作業を委ねる場合は [remote machine agent](./remote-machine-agent.md) を使います。local Herdr が SSH pane を制御する場合は [SSH remote shell](./ssh-remote-shell.md) を使います。
- workspace と pane の準備、対象 ID の確認、shell command の送信・結果確認、承認・引き継ぎは [`../SKILL.md`](../SKILL.md) に従います。

## Remote shell の詳細手順

### remote machine shell pattern: local Codex が shell pane を直接使う

- 対象 Herdr machine profile が事前登録済みであることを確認する。未登録や接続失敗の場合は作業を止め、状況を報告してユーザーの判断を待つ。profile を登録したり SSH に切り替えたりしない。
- 同じ task・repository・remote cwd の workspace / pane が安全に再利用できなければ、profile が指す remote Herdr に task workspace / tab / root shell pane を作る。作成確認や配置選択のためにユーザーを待たない。
- remote workspace に `ai-<hostname>-<name>` tab を用意する。root shell pane は `ai-<hostname>-<name>-shell1` とし、local Codex 用の remote Codex pane は作らない。workspace 作成直後の tab / root pane は、上記の初期命名例外を使ってそれぞれ別の label にする。
- hostname 未検証の新しい task では root pane と tab を `ai-remote-bootstrap-<name>` にして `hostname` / `pwd` を確認し、host / cwd が一致した後に tab を `ai-<hostname>-<name>`、pane を `ai-<hostname>-<name>-shell1` に rename する。同じ workspace に新規 tab を足す場合も新しい tab / root pane だけを命名し、既存 pane は rename しない。
- workspace / tab の作成形式は次のとおり。`<remote-cwd>` は user / docs で確認できる remote path を使う。workspace が既にあり tab / pane だけがない場合は `workspace create` ではなく `tab create --workspace <workspace-id> ...` を使う。作成 command は `--no-focus` を付ける。

  ```bash
  herdr --machine <profile> workspace create --cwd <remote-cwd> --label <task-label> --no-focus
  herdr --machine <profile> tab rename <returned-tab-id> ai-remote-bootstrap-<name>
  herdr --machine <profile> pane rename <returned-root-pane-id> ai-remote-bootstrap-<name>
  ```

  既存 workspace に tab を追加するときは `herdr --machine <profile> tab create --workspace <workspace-id> --label ai-remote-bootstrap-<name> --cwd <remote-cwd> --no-focus` を使い、返された root pane ID をすぐ `ai-remote-bootstrap-<name>` に rename します。
- local Codex はすべての remote Herdr control command に `herdr --machine <profile>` を付け、remote workspace と pane ID を使う。project command は `herdr --machine <profile> pane run <shell-pane-id> "<command>"` で remote shell pane に送り、`pane wait-output` / `pane read` で結果を確認する。
- 既存 pane を再利用する場合は [入力前の状態確認](../SKILL.md#既存の-shell-pane-への入力前に状態を確認する) を行う。project command の前に shell pane から `hostname` と `pwd` を確認し、依頼された remote machine と cwd に一致することを照合する。一致しない場合や認証・秘密情報を求められた場合は停止して報告し、ユーザーの判断を待つ。
- 中断した作業は [再開時の照合](../SKILL.md#再開時の照合) を済ませてから残りの project command を送る。新しく用意した pane は、前回の操作や成果物を照合するためにも使える。
- local Codex の内部 shell は Herdr control command に限る。この pattern では remote Codex を起動せず、SSH session も作らない。
