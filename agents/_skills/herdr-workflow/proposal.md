# herdr-workflow skill の提案・設計記録

状態: workflow の方針、workspace の作成単位、命名、Codex の起動 option と初回 prompt は合意済み。実行手順は [SKILL.md](./SKILL.md)、仕様と出典は [SPEC.md](./SPEC.md) を参照する。

## 目的

ローカル Herdr で Codex と作業 shell を `ai-<any>` / `ai-<any>-shell<M>` に分ける。`<any>` は担当 role、作業名、目的などを表す任意の短い識別子で、必ず role を示す必要はない。例として role 名の `main` や作業名の `build` を使える。作業 shell は local machine の shell としても、SSH 接続中の remote shell としても使える。別経路として remote Herdr 上の Codex agent を指揮する workflow も扱う。shell 操作は Herdr pane に集め、非秘密の入力は利用者が `ai-` pane へ直接行える。秘密情報が必要なときは `ai-` pane への入力を避けて利用者へ引き継ぎ、秘密を入力せず継続する方法がなければ workflow を止める。local Codex が remote agent への prompt、結果、通常の承認を仲介し、必要な場面だけ人へ escalation する。

## workflow のイメージ

### remote Herdr 経路

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant LocalCodex as ローカル Codex
    participant LocalHerdr as ローカル Herdr
    participant RemoteHerdr as リモート Herdr
    participant RemoteCodex as リモート Codex
    participant ShellPane as Remote shell pane

    Human->>LocalCodex: remote 環境が必要な作業を依頼
    LocalCodex->>LocalHerdr: HERDR_ENV、CLI、対象 machine を確認
    LocalHerdr->>RemoteHerdr: --machine profile で workspace / tab / pane を照会
    LocalHerdr-->>LocalCodex: machine + workspace ID + tab / pane ID
    LocalCodex->>RemoteHerdr: 同じ作業単位の workspace を再利用、または新規作成
    Note over LocalCodex,RemoteHerdr: tab と Codex pane は ai-<any>。shell pane は ai-<any>-shell<M>
    RemoteHerdr->>RemoteCodex: shell pane 準備後、ai-<any> pane で codex --no-daemon を起動
    LocalCodex->>RemoteHerdr: 初回 prompt（識別子、必要ならrole、pane ID、shell routing）
    RemoteHerdr->>RemoteCodex: 初回 prompt を中継
    RemoteCodex->>RemoteHerdr: 指定 shell pane から host / cwd を確認
    RemoteHerdr-->>LocalCodex: 初期確認結果
    LocalCodex->>RemoteHerdr: 確認後に実作業の prompt を送る
    RemoteHerdr->>RemoteCodex: 作業 prompt を中継

    loop 作業が終わるまで
        RemoteCodex->>RemoteHerdr: Herdr CLI で shell pane を操作
        RemoteHerdr->>ShellPane: project command を実行
        ShellPane-->>RemoteHerdr: output または入力待ち
        RemoteHerdr-->>RemoteCodex: pane の状態と output

        opt sudo / 秘密情報など人の判断が必要
            RemoteCodex-->>LocalCodex: 必要な判断・認証を報告（秘密は含めない）
            LocalCodex-->>Human: 操作の目的と影響を説明して引き継ぐ
            Human-->>LocalCodex: 秘密を含めず、手順の完了または中止を伝える
            LocalCodex->>RemoteHerdr: 利用者の確認後に ai- pane 上の作業を再開
        end

        opt remote Codex が承認待ち
            RemoteHerdr-->>LocalCodex: agent が blocked
            LocalCodex->>RemoteHerdr: 内容を読み、通常 approval または escalation を判断
            alt 明確に依頼範囲内の通常 approval
                LocalCodex->>RemoteHerdr: agent UI に応答
            else 人の判断が必要
                LocalCodex-->>Human: 内容と影響を説明して確認
                Human-->>LocalCodex: 判断を返す
                LocalCodex->>RemoteHerdr: 人の判断を中継
            end
        end
    end

    RemoteCodex-->>RemoteHerdr: 担当結果を返す
    RemoteHerdr-->>LocalCodex: 結果と remote 状態
    LocalCodex-->>Human: 結果、残存状態、必要な次の操作を報告
    Note over LocalCodex,RemoteHerdr: 完了後も workspace と pane は残す
```

### local agent の shell pane 経路

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant LocalCodex as ローカル Codex
    participant LocalHerdr as ローカル Herdr
    participant AgentPane as ai-main Codex pane
    participant ShellPane as ai-main-shell1
    participant Target as local machine or SSH host

    Note over LocalCodex,AgentPane: 対話型 Codex は codex --no-daemon で起動
    Human->>LocalCodex: local / SSH 作業、接続先、cwd、作業を指定
    LocalCodex->>LocalHerdr: 一覧を許可 fields に絞り ID を確認
    LocalCodex->>AgentPane: ai-main tab / pane label を確認
    LocalCodex->>ShellPane: ai-main-shell1 label と所属 tab を確認
    LocalCodex->>AgentPane: 初回 prompt で shell pane ID と Herdr 経由の shell 利用を指定

    alt local machine で作業
        LocalCodex->>ShellPane: hostname / pwd などで local target を照合
        ShellPane->>Target: local shell command
    else SSH session で作業
        Human->>ShellPane: SSH 接続を開始（秘密情報は入力しない）
        LocalCodex->>ShellPane: hostname / pwd などで SSH target を照合
        ShellPane->>Target: SSH shell command
    end

    Target-->>ShellPane: 接続先、cwd、command result
    ShellPane-->>LocalCodex: Herdr pane read / wait-output で結果を確認

    opt 秘密情報、再認証、disconnect、接続先不一致
        LocalCodex-->>Human: 作業を止めて状態と必要な対応を報告
    end
```

## 合意済みの最小ルール

- 既存 tab / pane の操作対象は、tab と pane の label がともに `ai-` で始まるものだけ。
- 対話型 Codex は `codex --no-daemon` で起動する。Herdr `agent start --kind codex` では `-- --no-daemon` を渡す。
- tab と Codex pane は同じ `ai-<any>` とする。`<any>` は任意の短い識別子で、担当 role に限らず作業名や目的名でもよい。例は role 名の `ai-main`、`ai-reviewer` と作業名の `ai-build`。
- local Herdr の作業 shell は `ai-<any>-shell<M>` とする。local と SSH のどちらに接続しても同じ名前を使い、SSH 専用 prefix / tab は作らない。
- `M` は `<any>` 識別子ごとに 1 から付ける。同じ role / 作業名の agent を複数置く場合は担当範囲などで識別子を区別する。
- Codex 起動後、実作業の prompt より前に識別子、対象 ID、使用 shell pane ID、Herdr 経由の shell routing、host / cwd の照合、秘密情報の禁止を初回 prompt で伝える。担当 role があればそれも伝える。初期確認の報告を受けてから実作業を依頼する。
- 一覧では workspace の ID / label、tab の ID / workspace ID / label、pane の ID / workspace ID / tab ID / label だけを確認する。Herdr の一覧は focus、件数、cwd、agent 状態、session 情報、tokens なども返し得るため、生の出力を読まず許可 fields に絞る。非 `ai-` pane は除外対象として扱い、内容・状態の参照、操作、報告をしない。
- 新規作成時は Herdr が tab と root pane を作るため、作成応答で返された ID に限り、選んだ `<any>` 識別子の `ai-<any>` へ直ちに rename する bootstrap 例外を認める。命名確認が済むまでは内容を読まず、入力や focus などを行わない。
- label は表示名であり ID ではない。利用者向けの座標は machine + workspace ID + tab label、実操作は machine、workspace ID、tab / pane ID で特定する。machine 名を tab / pane label に含めない。
- 同じ machine + workspace 内で tab label / `<any>` 識別子を重複させず、別 workspace / machine では再利用できる。
- workspace は独立して完了・レビュー・再開できる作業単位ごとに一つ作る。たとえば一つの不具合対応の調査・修正・レビューは同じ workspace にまとめる。手順、フェーズ、agent ごとには分けず、同じ成果を担当する agent は一つの workspace の別 tab に置く。
- 独立して完了・レビューできる別依頼は新しい workspace にする。同じ依頼を再開するときは machine + workspace ID、目的、repository / cwd、状態を確認する。label は task の短い説明であり、似ているだけでは再利用しない。
- workspace ID は Herdr server ごとに管理される。local Herdr の shell pane から SSH する場合は local workspace を使う。remote Herdr を操作する場合は remote server に workspace を作る。同じ work unit が local と remote の両方を使う場合は、server ごとに workspace を持つ。
- workspace は filesystem / Git checkout を分離しない。並行作業の範囲が重なる場合は直列化するか、利用者と合意して worktree を分ける。workflow 完了後も workspace を自動 close しない。
- Codex を起動する pane は tab ごとに一つで、pane label は tab label と同じ `ai-<any>` にする。shell pane は対応する `ai-<any>-shell<M>` とする。`<any>` は担当 role に限らない。
- role を識別子に使う場合の例は main agent の `ai-main`、実装 agent の `ai-implementer`、review agent の `ai-reviewer`。role を label に含める必要はなく、各 agent は選んだ `ai-<any>` の専用 tab を持つ。
- remote Codex の内部 shell は Herdr CLI の control 用に限り、実際の project shell command は対応する shell pane で実行する。
- shell routing は運用指示であり、Herdr CLI が Codex の内部 shell 使用を強制的に遮断するわけではない。強制制限が必要な場合は Codex 側の tool / permission 設定が別途必要。
- agent 間の prompt と結果は local Codex が中継する。local Codex が扱うのは明確に依頼範囲内の通常 approval であり、sudo、認証情報、破壊的・影響の大きい操作、曖昧な判断は人へ引き継ぐ。
- password、token、private key などの秘密情報を `ai-` pane に入力しない。必要な場合は作業を止めて利用者へ引き継ぐ。秘密を入力せず継続できる方法がなければ workflow を停止する。
- `HERDR_ENV=1` は pane 内で Herdr skill / CLI を使うための条件。zsh から Herdr 自体を起動するときは `unset HERDR_ENV` を行う。
- local Herdr shell は local machine または SSH session に使い、remote Herdr は remote Codex orchestration に使う。利用者指定の経路を保ち、失敗時に自動で切り替えない。

## workflow パターン

### 1. 単独 agent

main agent (`ai-main`) が計画と実作業を行う。小さく明確な remote task を進める基本形。

### 2. main / worker の review-fix loop

main agent (`ai-main`) が計画・統合・レビューを行い、worker agent (`ai-implementer`) が実装・修正を行う。local Codex が main agent の計画を worker agent に渡し、実装結果を main agent に戻す。指摘があれば同じ経路で修正を依頼する。初期 multi-agent workflow の default。

### 3. 独立 task の fan-out / fan-in

main agent (`ai-main`) が独立した担当範囲に分解し、`ai-api`、`ai-docs` などの追加 agent が並列作業して、main agent が結果を統合する。同じ checkout の同じファイルを複数 agent が同時に変更しない。変更範囲が重なる場合は直列化するか、worktree の利用について利用者と合意する。

### 4. 実装 agent と独立 review agent

implementer (`ai-implementer`) が実装し、reviewer (`ai-reviewer`) は read-only で差分をレビューする。reviewer は修正せず、指摘を local Codex 経由で implementer に返し、修正後に再確認する。

### 5. local shell または SSH shell での単独作業

local Codex が `ai-main` pane から `ai-main-shell1` の command を実行する。shell pane は local shell のままでも SSH session に接続してもよい。接続先と cwd を確認してから作業し、秘密情報が必要なら停止して利用者へ引き継ぐ。

## 実行時に確認する条件

- Herdr CLI の実際の syntax は対象 machine の `herdr --help` と command group を確認する。
- remote 操作前に saved machine profile、remote Herdr server、API compatibility、remote cwd を確認する。
- local shell / SSH shell 経路では local Herdr command に `--machine` を付けず、`ai-<any>-shell<M>` pane ID を使う。接続先・cwd を確認できない場合や SSH が切断された場合は停止する。
- Herdr の blocked / timeout / connection error は未送信・未実行の証拠ではない。状態を調べる前に prompt や mutation を再送しない。
- Herdr の `--machine` forwarding は interactive terminal attachment を転送しない。remote Herdr 経路の人の操作と local shell pane の非秘密入力は、利用者が Herdr UI から行う。秘密情報は `ai-` pane に入力しない。
