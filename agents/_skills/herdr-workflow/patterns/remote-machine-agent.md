# Remote machine agent

## 適用場面

対応する saved remote Herdr profile があり、remote host 上の作業に remote Herdr を使う場合に、小さく明確な task を一つの Codex agent で進めます。実際の hostname を `<hostname>` とすると、`ai-<hostname>-main` が計画、実作業、結果の確認を担当し、shell pane は `ai-<hostname>-main-shell1` とします。local Codex は利用者との窓口であり、remote agent への依頼と結果の受け取りを仲介します。図中の `hostname` は接続先で確認した実際の remote hostname に置き換えます。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Local as ローカル Codex
    participant Herdr as Remote Herdr
    participant Main as ai-hostname-main Codex
    participant Shell as ai-hostname-main-shell1

    Human->>Local: remote task と対象 machine を指定
    Local->>Herdr: profile、workspace、ai- pane を確認
    Local->>Herdr: shell pane を用意し Codex を起動
    Herdr->>Main: codex --no-daemon で起動
    Local->>Herdr: agent の状態と再利用する shell pane の入力待ちを確認
    Herdr->>Main: 照合先 hostname と cwd を添えた初回指示を中継
    Main-->>Herdr: hostname と cwd の照合結果を報告
    Herdr-->>Local: 照合結果を中継
    Local->>Herdr: 一致と指示待ちを確認して作業 prompt を送信
    Herdr->>Main: 作業内容を中継

    loop 作業と結果確認
        Main->>Herdr: shell command を依頼
        Herdr->>Shell: pane run で project command を実行
        Shell-->>Herdr: command output
        Herdr-->>Main: pane 状態と output
    end

    opt 利用者の判断が必要
        Main-->>Herdr: 停止理由を報告
        Herdr-->>Local: 必要な判断を返す
        Local-->>Human: 目的と影響を説明して引き継ぐ
        Human-->>Local: 判断または対応結果
        Local->>Herdr: 確認後に再開
    end

    Main-->>Herdr: 作業結果を報告
    Herdr-->>Local: agent と pane の状態、結果
    Local-->>Human: 完了内容と残作業を報告
```

## 運用

- 小さく明確な作業範囲を一つの agent で扱えるときに選びます。
- `ai-hostname-main` と `ai-hostname-main-shell1` は同じ remote workspace に置きます。起動、初回 prompt、shell pane の確認は [`../SKILL.md`](../SKILL.md) に従います。
- local Codex は登録済み profile が指す remote Herdr 上で、依頼に合う workspace / tab / Codex pane / shell pane を自動で再利用または作成します。安全に再利用できる workspace がなければ task label と確認済み remote cwd で新しく作り、作成や pane 名・分割方向のためにユーザーを待ちません。
- workspace と cwd を確認したら remote Codex を起動します。[初回 prompt](../SKILL.md#初回-prompt) に従い、送信先の agent と再利用する shell pane の状態を確かめてから初回指示を送ります。新規作業は host / cwd の初回確認が済んだら依頼済みの範囲で始めます。中断した作業は [再開時の照合](../SKILL.md#再開時の照合) を済ませてから残りの作業を依頼します。
- sudo、秘密情報、曖昧な判断が必要になった場合は作業を止め、local Codex 経由で利用者へ引き継ぎます。

## 起動と指揮の詳細手順

### remote machine agent pattern: agent tab と shell pane を用意する

各 Codex agent は専用 tab を一つ使い、tab の root pane で起動する。remote hostname が未検証でも利用者に尋ねて UI 準備を待たず、新しい task workspace または task tab の root pane を bootstrap pane として使って確認する。命名は次の通り。

| 用途 | label |
| --- | --- |
| role 名を使う例: main / implementer / reviewer | `ai-<hostname>-main`, `ai-<hostname>-implementer`, `ai-<hostname>-reviewer` |
| 作業・目的名を使う例 | `ai-<hostname>-build`, `ai-<hostname>-incident-482` |
| 対応する agent の shell pane | `ai-<hostname>-<name>-shell<M>` |

一つの tab に Codex pane は一つだけ置き、Codex pane label は tab label と同じにする。pane 名には接続先で確認した hostname を含め、hostname の後ろに role、作業名、目的などの識別子を置く。shell pane は同じ名前に `-shell<M>` を付け、agent ごとに `shell1`, `shell2`, ... と採番する。Herdr machine profile 名ではなく、実際の remote hostname を使う。main agent は主に計画・統合・レビュー、追加 agent は実装などの担当を持つが、その役割を必ず label に含める必要はない。

同じ作業・repository・remote cwd と確認できる workspace / agent は再利用する。適切な workspace がなければ task label と remote cwd で作成し、workspace・tab・pane の選択をユーザーに求めない。新規 workspace を作る場合は、workspace 作成レスポンスから workspace / tab / pane ID を取得し、上記の初期命名例外を使って最初の tab と root pane を命名する。既存 workspace に追加する tab は選んだ識別子で `--label ai-<any>` を指定し、返された root pane も同じ `ai-<any>` に rename する。各 agent pane から shell pane を split し、返された ID で `ai-<any>-shell<M>` に rename する。作成・split は `--no-focus` を使い、利用者の focus を維持する。

remote command の形は `herdr --machine <profile> ...` とする。local target では prefix を省略する。新しい workspace は task label と確認済み remote cwd を指定して作り、作成応答の JSON から ID を得る。

remote hostname が未検証の新規 task workspace / tab では、作成した root pane を `ai-remote-bootstrap-<name>` としてから `hostname` / `pwd` を確認する。host / cwd が一致したら今回作った tab / pane を `ai-<hostname>-main` に rename し、その後 shell pane を split して Codex を起動する。既存 pane はこの手順で rename しない。

split 前に、上記の `ai-` 対象確認と layout 情報の絞り込みを行ったうえで対象 pane の寸法を確認し、幅が広ければ `right`、狭い・縦長なら `down` を選ぶ。寸法を安全に取得できない場合は既定で `down` を使い、配置選択のためにユーザーを待たない。次の例は `right` を使う場合である。

```bash
herdr --machine <profile> workspace create \
  --cwd <remote-cwd> --label <task-label> --no-focus
herdr --machine <profile> tab rename <returned-tab-id> ai-<any>
herdr --machine <profile> pane rename <returned-pane-id> ai-<any>
herdr --machine <profile> pane split <agent-pane-id> \
  --direction right --cwd <remote-cwd> --no-focus
herdr --machine <profile> pane rename <returned-shell-pane-id> ai-<any>-shell1
herdr --machine <profile> agent start <live-agent-name> \
  --kind codex --pane <agent-pane-id> -- --no-daemon
```

[初回 prompt](../SKILL.md#初回-prompt) に従い、agent が指示を受け付けられる状態を確認する。既存 shell pane を割り当てる場合は、初回指示を送る前にシェルが入力を待っていることも確かめる。

```bash
herdr --machine <profile> agent prompt <live-agent-name> \
  "<bootstrap prompt: identifier <any>, assignment, optional role, target IDs, ai-<any>-shell1 pane ID, expected execution hostname and cwd, shell-routing rules, check pane readiness before host/cwd, report the match, then wait>" \
  --wait --timeout 120000
```

ローカル Codex は、初回確認で報告された hostname と cwd が両方とも指定値に一致し、agent が指示待ちであることを確認してから作業 prompt を送る。中断した作業の場合は、さらに [再開時の照合](../SKILL.md#再開時の照合) を済ませてから残りの作業を依頼する。

```bash
herdr --machine <profile> agent prompt <live-agent-name> \
  "<task prompt>" --wait --timeout 120000
```

上記の `<...>` は、対象 machine の実際の profile / path / ID / prompt に置き換える。例をそのまま入力しない。

追加 agent 用の tab は `tab create --workspace <workspace-id> --label ai-<any> --cwd <remote-cwd> --no-focus` で作る。作成応答の root pane を直ちに同じ `ai-<any>` に rename し、shell pane を用意して ID を得てから agent を起動する。追加 agent にも [初回 prompt](../SKILL.md#初回-prompt) で照合先 hostname と cwd を渡し、両方の一致と指示待ちを確認してから作業を依頼する。remote agent 自身が shell pane を操作するときは、その remote server の pane ID を使った `herdr pane run <shell-pane-id> "<project command>"` と `herdr pane read <shell-pane-id>` などを使う。

Herdr の `agent start` に渡す live agent name は tab label と別の値である。live name は server 内で一意な短い名前を付け、返却 ID も記録する。たとえば tab label が `ai-buildhost-main` でも live name は workspace ID と role を使った `ai-w7-main` にできる。最大 32 文字などの現行制約を `herdr agent` help で確認する。

Codex は既存の ai tab / pane だけを再利用する。同じ作業の agent が実行中なら二重起動せず状態確認を続ける。別の進行中作業が同じ checkout を変更し得る場合は作業を直列化するか、必要な判断をユーザーに確認する。安全に再利用できる pane がないときは新しい tab / pane を作る。`agent start` は Herdr が認識できる idle な pane に対して行い、起動後に Herdr の agent 状態を確認してから prompt を送る。起動が `agent_not_ready` で返った場合は `agent read` などで状態を調べ、idle になる前に prompt を送らない。

### remote agent を指揮する

中断した作業では、既存 agent の再利用時も起動し直した場合も、[再開時の照合](../SKILL.md#再開時の照合) で前回の操作と反映範囲を確認してから残りの作業を依頼する。前回の操作が続いている agent は出力と状態を読み取る。照合を remote Codex に頼む場合は、指示待ちの agent に状態や成果物の読み取りを依頼する。

remote agent への prompt と応答の収集には `herdr --machine <profile> agent prompt/read/wait` を使う。prompt には少なくとも担当範囲・作業目的、remote cwd、対象 shell pane ID、内部 shell の使用制限、完了時に返す情報を含める。agent role が定義されている場合はそれも伝える。

remote agent には次を伝える。

- Herdr CLI は pane と agent を制御するために使う。
- プロジェクトの shell command は Codex pane と同じ `<any>` 識別子を持つ `ai-<any>-shell<M>` pane に `pane run` などで送り、その pane から出力を読む。
- agent 自身の Codex shell から、Herdr CLI 以外の作業 command を実行しない。
- ほかの Codex agent に直接 prompt を送らない。計画や結果はローカル Codex に返し、ローカル Codex が次の agent に中継する。
- 結果を確認できない操作を残して止まる場合は、操作の概要、最後に確認した事実、未確認の点、照合に使える ID や成果物をローカル Codex に報告する。
- sudo、認証情報、削除や影響の大きい変更、依頼の範囲外の判断では停止し、必要な判断をローカル Codex に返す。

この shell routing は skill と prompt による運用規則であり、Herdr CLI や Codex が内部 shell の使用を技術的に遮断するものではない。内部 shell の使用自体を強制的に禁止する必要がある場合、Codex 側の tool / permission 制限を別途確認・設定できるまで実作業を始めない。

command が shell pane に受理されたことは、処理が完了したことを意味しない。`pane wait-output` / `pane read` で状態と結果を確認し、次の command を送る。`agent prompt --wait` の timeout や `agent_prompt_stalled` は prompt が未送信だった証拠ではない。agent の状態と出力を確認するまでは prompt を再送しない。結果が不明なまま中断する場合、対応する [既存のタスク記録](../SKILL.md#中断引き継ぎ時のタスク記録) を更新できれば、ローカル Codex は自分で確認した事実と remote agent から得られた報告を残す。
