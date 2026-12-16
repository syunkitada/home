# SSH remote shell での単独作業

## 適用場面

この文書と図の `hostname` は、接続先で確認した実際の remote hostname に置き換えます。localhost 以外を対象にする作業では Herdr を使います。SSH はユーザーの指示または依頼に関連する docs / runbook が接続先と手順を示している場合だけ開始します。

local Codex が local Herdr の `ai-<hostname>-<name>-shell<M>` pane を制御し、SSH で接続した remote host 上で作業します。Codex tab / pane は対応する `ai-<hostname>-<name>` を使います。Herdr workspace と pane は local Herdr が管理しますが、project command は接続を確認した remote host だけで実行します。この pattern では remote Herdr 上の Codex agent は起動しません。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Codex as Local Codex (ai-hostname-main)
    participant Herdr as Local Herdr
    participant Shell as ai-hostname-main-shell1
    participant RemoteHost as 指定された SSH host

    Human->>Codex: task / 関連 docs から SSH host、cwd、手順を確認
    Codex->>Herdr: ai- tab / pane と ID を確認
    Codex->>Herdr: SSH remote shell 専用の routing を指示
    Note over Human,Codex: SSH の指示がなければ接続せず、ユーザーに確認
    Human->>Shell: 指示された手順で SSH 接続（秘密情報を pane に入力しない）
    Shell->>RemoteHost: SSH session を確立
    Codex->>Herdr: pane 経由で hostname / pwd を確認
    Herdr->>Shell: 確認 command を実行
    Shell->>RemoteHost: remote host 上で確認
    RemoteHost-->>Shell: hostname、remote cwd、output
    Shell-->>Herdr: pane output
    Herdr-->>Codex: 接続先と cwd の確認結果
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

- pane を作る前に remote hostname を確認します。図の `hostname` は実際の値に置き換えてください。
- localhost 以外の対象には Herdr pane を使い、project command をその pane から実行します。
- SSH はユーザーの指示、または依頼に関連する docs / runbook が接続先と手順を示している場合だけ開始します。
- 実行先は指示された SSH remote host だけです。`hostname` と `pwd` で照合し、local machine 上では project command を実行しません。
- SSH 認証には秘密入力を要しない方法を使います。SSH 接続、認証、host / cwd 照合に失敗したら、host とエラー内容を報告してユーザーに続行方法の判断を求めます。別 host / 認証方法を試したり local に fallback したりしません。秘密情報を `ai-` pane に入力しません。
- disconnect や再認証後はユーザーの判断を待ちます。再開が決まったら接続先と shell history の安全性を確認し、`hostname` / `pwd` を再確認してから remote command を再開します。安全を確認できない場合は新しい SSH shell pane を使います。
- local Herdr command に `--machine` を付けません。Herdr が pane を制御し、project command は SSH session を通じて remote host 上で実行します。
- shell pane の準備、`ai-` label の確認、Codex 内部 shell の制限は [`../SKILL.md`](../SKILL.md) に従います。

## SSH remote shell の実行手順

### SSH remote shell pattern: hostname を pane 名に含める

- 確認済み hostname を含む `ai-<hostname>-<name>` を Codex tab / pane に、`ai-<hostname>-<name>-shell<M>` を作業 shell pane に使う。hostname を事前に確認できない場合は remote 作業用 pane を作る前に確認する。
- ユーザーの指示または依頼に関連する docs / runbook が SSH 接続先と手順を示している場合に限り、その host への SSH session を確立する。指示がない場合や接続先が不明な場合は SSH を開始せず、ユーザーに確認する。
- 指示された手順に従って local Herdr の shell pane から SSH session を確立する。SSH agent など秘密入力を要しない認証方法を使い、秘密情報を `ai-` pane に入力しない。
- 接続後に `hostname` と `pwd` で remote host と cwd を照合する。project command は確認済み SSH session を通じて remote host 上だけで実行する。local machine 上で代わりに実行しない。
- SSH 接続、認証、接続先照合に失敗したら停止し、host とエラー内容を報告してユーザーに続行方法の判断を求める。別 host / 認証方法を試したり、local shell に fallback したりしない。判断があるまで SSH に依存する作業を再開しない。
- disconnect や再認証が発生した場合も、ユーザーへ報告して判断を待つ。再開が決まった場合は接続先と shell history の安全性を確認し、`hostname` / `pwd` を再確認する。安全性を確認できない場合は新しい SSH shell pane を使う。
