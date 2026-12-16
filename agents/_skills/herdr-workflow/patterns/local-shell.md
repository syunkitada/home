# Local shell の単独作業

## 適用場面

local Codex が local Herdr の shell pane を通じて作業する、基本の local 作業 pattern です。手順書に沿う local 作業でも、その手順の shell command はこの pane から実行します。Codex pane を使う場合は tab / Codex pane を `ai-local-<name>`、対応する shell pane を `ai-local-<name>-shell<M>` と命名します。local Codex が Herdr を外から制御する場合は task workspace / tab を用意し、root pane を shell として使います。この pattern では SSH 接続を開始せず、project command は local shell で実行します。remote host や remote Herdr 上の作業は対象外です。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Codex as Local Codex
    participant Herdr as Local Herdr
    participant Shell as ai-local-main-shell1
    participant LocalHost as Local shell

    Human->>Codex: local shell 作業、cwd、内容を指定
    Codex->>Herdr: 同じ作業の workspace / pane を探す
    alt 安全に再利用できる pane がある
        Herdr-->>Codex: workspace / pane ID と label
    else 再利用できる pane がない
        Codex->>Herdr: task workspace / tab / shell pane を作成
        Herdr-->>Codex: 作成した ID
    end
    Codex->>Herdr: hostname / pwd の確認を依頼
    Herdr->>Shell: 確認 command を実行
    Shell->>LocalHost: local command を実行
    LocalHost-->>Shell: hostname、cwd、output
    Shell-->>Herdr: pane output
    Herdr-->>Codex: 確認結果
    Note over Codex,LocalHost: hostname と cwd を確認してから作業

    loop 作業と結果確認
        Codex->>Herdr: project command を shell pane に送信
        Herdr->>Shell: pane run
        Shell->>LocalHost: local command を実行
        LocalHost-->>Shell: output または入力待ち
        Shell-->>Herdr: pane output
        Herdr-->>Codex: 状態と結果を返す
    end

    opt SSH 接続、host 不一致、秘密情報の要求
        Codex-->>Human: 停止して状態と必要な対応を報告
    end

    Codex-->>Human: 作業結果と残作業を報告
```

## 運用

- local Codex は local Herdr の workspace / tab / pane を再利用または準備し、作成や配置のために利用者の UI 操作を待ちません。同じ task の workspace / pane が安全に再利用できなければ、task 名と既知の local cwd から新規 workspace を作ります。既存の非 `ai-` pane は操作しません。
- Codex pane が task tab 内にある場合は tab / Codex pane を `ai-local-<name>`、shell pane を `ai-local-<name>-shell<M>` にします。local Codex が外から Herdr を制御する場合は tab を `ai-local-<name>`、root shell pane を `ai-local-<name>-shell1` とし、別の Codex agent を起動しません。`hostname` と `pwd` などで local host と cwd を確認してから project command を実行します。pane が SSH session に変わった、host が一致しない、または実行先を特定できない場合は停止します。
- local Herdr command に `--machine` を付けません。project command は割り当てた local shell pane で実行し、結果も同じ pane で確認します。
- shell pane の準備、`ai-` label の確認、Codex 内部 shell の制限は [`../SKILL.md`](../SKILL.md) に従います。

## Local shell の実行手順

### Local shell pattern: `ai-local-<name>` を使う

- Codex pane を task tab 内に置く場合は tab / Codex pane を `ai-local-<name>`、作業 shell pane を `ai-local-<name>-shell<M>` と命名する。例は `ai-local-main` と `ai-local-main-shell1`。
- 同じ task の workspace / pane が安全に再利用できなければ、local Codex が task 名と既知の local cwd で workspace / task tab を作る。外から制御する場合は root pane を `ai-local-<name>-shell1` として直接使い、local Codex を重複起動しない。task tab を用意するためにユーザーへ確認しない。
- 新しい workspace では作成応答の ID を使って tab / root shell pane を命名し、作成時は `--no-focus` で現在の focus を保つ。既存 workspace に task pane がない場合は新しい task tab を作ります。

  ```bash
  herdr workspace create --cwd <local-cwd> --label <task-label> --env HERDR_ENV=1 --no-focus
  herdr tab rename <returned-tab-id> ai-local-<name>
  herdr pane rename <returned-root-pane-id> ai-local-<name>-shell1
  ```

  `<local-cwd>` は local Herdr shell の現在の cwd です。既存 workspace に tab だけを追加する場合は `tab create --workspace <workspace-id> --label ai-local-<name> --cwd <local-cwd> --env HERDR_ENV=1 --no-focus` を使い、返された root pane を `ai-local-<name>-shell1` に rename します。
- local 作業と local machine を対象にする手順書にはこの pattern を使う。手順の project command は local shell pane だけで実行し、SSH 接続を開始せず、remote host や remote Herdr 上では command を実行しない。
- `hostname` と `pwd` を確認してから作業を始める。shell pane が SSH session に変わった、host / cwd を確認できない、または想定と異なる場合は停止する。
- SSH や remote Herdr へ自動で切り替えない。remote 作業が必要になったら、local 作業を止めて SSH remote shell または remote Herdr の pattern を選び直す。
