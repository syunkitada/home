# Local shell の単独作業

## 適用場面

local Codex が local Herdr の shell pane を通じて作業する、基本の local 作業 pattern です。手順書に沿う local 作業でも、その手順の shell command はこの pane から実行します。tab と Codex pane は `ai-local-<name>`、対応する shell pane は `ai-local-<name>-shell<M>` と命名します。この pattern では SSH 接続を開始せず、project command は local shell で実行します。remote host や remote Herdr 上の作業は対象外です。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Codex as Local Codex (ai-local-main)
    participant Herdr as Local Herdr
    participant Shell as ai-local-main-shell1
    participant LocalHost as Local shell

    Human->>Codex: local shell 作業、cwd、内容を指定
    Codex->>Herdr: ai- tab / pane と ID を確認
    Codex->>Herdr: local shell 専用の routing を指示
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

- project command は local shell だけで実行します。SSH 接続、remote Herdr、remote host 上での command 実行はこの pattern に含めません。
- tab と Codex pane は `ai-local-<name>`、shell pane は `ai-local-<name>-shell<M>` にします。例は `ai-local-main` と `ai-local-main-shell1` です。`hostname` と `pwd` などで local host と cwd を確認してから project command を実行します。pane が SSH session に変わった、host が一致しない、または実行先を特定できない場合は停止します。
- local Herdr command に `--machine` を付けません。project command は割り当てた local shell pane で実行し、結果も同じ pane で確認します。
- shell pane の準備、`ai-` label の確認、Codex 内部 shell の制限は [`../SKILL.md`](../SKILL.md) に従います。

## Local shell の実行手順

### Local shell pattern: `ai-local-<name>` を使う

- Codex tab と pane は `ai-local-<name>`、作業 shell pane は `ai-local-<name>-shell<M>` と命名する。例は `ai-local-main` と `ai-local-main-shell1`。
- local 作業と local machine を対象にする手順書にはこの pattern を使う。手順の project command は local shell pane だけで実行し、SSH 接続を開始せず、remote host や remote Herdr 上では command を実行しない。
- `hostname` と `pwd` を確認してから作業を始める。shell pane が SSH session に変わった、host / cwd を確認できない、または想定と異なる場合は停止する。
- SSH や remote Herdr へ自動で切り替えない。remote 作業が必要になったら、local 作業を止めて SSH remote shell または remote Herdr の pattern を選び直す。
