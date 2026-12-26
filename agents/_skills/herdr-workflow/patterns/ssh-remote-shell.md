# SSH remote shell での単独作業

## 適用場面

この文書と図の `hostname` は、接続先で確認した実際の remote hostname に置き換えます。localhost 以外を対象にする作業では Herdr を使います。SSH はユーザーの指示または依頼に関連する docs / runbook が接続先と手順を示している場合だけ開始します。

この pattern では、ローカル Codex 自身が local Herdr の workspace / tab / shell pane を選び、必要なら作成します。pane から指示された SSH 接続を行い、確認後に remote host 上で作業します。Herdr command はローカル Codex の control shell から実行し、project command は `ai-<hostname>-<name>-shell<M>` pane に送ります。別の remote Codex agent は起動しません。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Codex as Local Codex
    participant Herdr as Local Herdr
    participant Shell as ai-hostname-main-shell1
    participant RemoteHost as 指定された SSH host

    Human->>Codex: task / 関連 docs から SSH host、cwd、手順を確認
    Codex->>Herdr: 同じ作業の workspace / shell pane を探す
    alt 安全に再利用できる pane がある
        Herdr-->>Codex: workspace / pane ID と label
    else 再利用できる pane がない
        Codex->>Herdr: workspace と task tab / root shell pane を作成
        Herdr-->>Codex: 作成した ID
        Codex->>Herdr: 新しい tab / pane に bootstrap label を付ける
    end
    Note over Human,Codex: SSH の指示がなければ接続せず、ユーザーに確認
    Codex->>Herdr: 指示された SSH command を shell pane に送信
    Shell->>RemoteHost: SSH session を確立
    Codex->>Herdr: 接続直後に hostname を確認
    Herdr->>Shell: hostname command を実行
    Shell->>RemoteHost: 接続先を確認
    RemoteHost-->>Shell: hostname
    Shell-->>Herdr: pane output
    Herdr-->>Codex: 接続先の確認結果
    Codex->>Herdr: 接続先が一致した場合だけ指定 cwd を確認
    Herdr->>Shell: 指定 cwd へ移動して pwd を確認
    Shell->>RemoteHost: remote cwd を確認
    RemoteHost-->>Shell: remote cwd
    Shell-->>Herdr: pane output
    Herdr-->>Codex: cwd の確認結果
    Note over Codex,RemoteHost: 指定された remote host と cwd の一致を確認してから作業

    loop SSH 接続中の作業と結果確認
        Codex->>Herdr: project command を shell pane に送信
        Herdr->>Shell: pane run
        Shell->>RemoteHost: remote host 上で command を実行
        RemoteHost-->>Shell: output または入力待ち
        Shell-->>Herdr: pane output
        Herdr-->>Codex: 状態と結果を返す
    end

    opt SSH failure、接続先不一致、disconnect、再認証、秘密情報の要求
        Codex-->>Human: 失敗内容を報告し、続行方法の判断を求める
        Note over Codex,RemoteHost: 判断があるまで SSH に依存する作業を止め、別 host / 経路へ切り替えない
    end

    Codex-->>Human: remote 作業の結果と残作業を報告
```

## 運用

- SSH 接続先と手順を確認したら、ローカル Codex が local Herdr command を実行して workspace / tab / shell pane を準備します。作成や命名の確認、ユーザー側の UI 操作を待ちません。remote Herdr や remote Codex agent は使いません。
- 同じ作業・host・remote cwd と確認できる ai workspace / pane があれば再利用します。再利用できる pane がなければ、既存 workspace に task tab を作るか、新しい workspace を作ります。既存の非 `ai-` pane は参照・操作せず、既存 pane も rename しません。
- workspace の `--cwd` にはローカル Herdr shell の既知の cwd を使い、remote cwd を local path から推測しません。SSH 接続後に host を確認し、ユーザーまたは docs が指定した remote cwd を確認します。remote cwd を特定できない場合は、その情報だけを確認します。
- 新しい SSH task tab / root pane は、実 hostname を検証するまでは `ai-remote-bootstrap-<name>` とします。指示された SSH 接続だけを開始し、最初に `hostname` を確認して接続先を照合します。一致した場合だけ remote cwd へ移動して `pwd` を確認します。両方一致したら新規 tab を `ai-<hostname>-<name>`、root shell pane を `ai-<hostname>-<name>-shell1` に rename してから作業を開始します。
- localhost 以外の対象には Herdr pane を使い、project command をその pane から実行します。
- SSH はユーザーの指示、または依頼に関連する docs / runbook が接続先と手順を示している場合だけ開始します。
- 実行先は指示された SSH remote host だけです。`hostname` と `pwd` で照合し、local machine 上では project command を実行しません。
- SSH 認証には秘密入力を要しない方法を使います。SSH 接続、認証、host / cwd 照合に失敗したら、host とエラー内容を報告してユーザーに続行方法の判断を求めます。別 host / 認証方法を試したり local に fallback したりしません。秘密情報を `ai-` pane に入力しません。
- disconnect や再認証後はユーザーの判断を待ちます。再開が決まったら接続先と shell history の安全性を確認し、`hostname` / `pwd` を再確認してから remote command を再開します。安全を確認できない場合は新しい SSH shell pane を使います。
- local Herdr command に `--machine` を付けません。Herdr が pane を制御し、project command は SSH session を通じて remote host 上で実行します。
- shell pane の準備、`ai-` label の確認、Codex 内部 shell の制限は [`../SKILL.md`](../SKILL.md) に従います。

## SSH remote shell の実行手順

### SSH remote shell pattern: hostname を pane 名に含める

- ローカル Codex は local Herdr server を使うため `--machine` を付けない。Herdr の現行 help を確認してから、既存の適合 workspace / pane を探す。依頼された SSH 作業に合うものがなければ、ユーザーに作成を求めず次のどちらかを実行する。

  ```bash
  herdr workspace create --cwd <local-cwd> --label <task-label> --no-focus
  herdr tab rename <returned-tab-id> ai-remote-bootstrap-<name>
  herdr pane rename <returned-root-pane-id> ai-remote-bootstrap-<name>
  ```

  `<local-cwd>` はローカル Herdr shell の現在の cwd、`<task-label>` と `<name>` は依頼内容から決めます。ここに remote cwd を指定しません。同じ作業の workspace があって tab / pane だけがない場合は `tab create --workspace <workspace-id> --label ai-remote-bootstrap-<name> --cwd <local-cwd> --no-focus` を使い、返された root pane ID をすぐ `ai-remote-bootstrap-<name>` に rename する。作成応答の ID を使い、作成 command には `--no-focus` を指定して現在の focus を保つ。
- 作成した pane は実 hostname を確認する前に `ai-` label にしてから操作する。指示された SSH 接続だけを始め、秘密入力をせず接続できた場合に限り、まず `hostname` を指定 host と照合する。一致した場合だけ指定された remote cwd へ移動して `pwd` を照合する。両方一致したら、新規 tab を `ai-<hostname>-<name>`、root pane を `ai-<hostname>-<name>-shell1` に rename する。既存 pane は rename しない。
- ユーザーの指示または依頼に関連する docs / runbook が SSH 接続先と手順を示している場合に限り、その host への SSH session を確立する。指示がない場合や接続先が不明な場合は SSH を開始せず、ユーザーに確認する。
- 指示された手順に従って local Herdr の shell pane から SSH session を確立する。SSH agent など秘密入力を要しない認証方法を使い、秘密情報を `ai-` pane に入力しない。
- 接続後は最初に `hostname` だけで remote host を照合する。一致した場合だけ指定された remote cwd へ移動し、`pwd` で cwd を照合する。project command は両方の確認後、SSH session を通じて remote host 上だけで実行する。local machine 上で代わりに実行しない。
- SSH 接続、認証、接続先照合に失敗したら停止し、host とエラー内容を報告してユーザーに続行方法の判断を求める。別 host / 認証方法を試したり、local shell に fallback したりしない。判断があるまで SSH に依存する作業を再開しない。
- 既存 pane を再利用する場合は [入力前の状態確認](../SKILL.md#既存の-shell-pane-への入力前に状態を確認する) に従う。disconnect や再認証が発生した場合はユーザーへ報告して判断を待つ。結果が不明な操作は、更新可能な [既存のタスク記録](../SKILL.md#中断引き継ぎ時のタスク記録) に残す。再開が決まった場合は接続先と shell history の安全性を確認し、remote shell が入力可能な状態で `hostname` / `pwd` を再確認する。安全性を確認できない場合は新しい SSH shell pane を使う。
