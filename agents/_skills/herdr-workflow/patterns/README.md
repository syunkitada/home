# Workflow patterns

local machine 上の通常作業では Codex の shell を使います。Herdr pane を使う理由がある local 作業、または localhost 以外を対象にする作業では、対象に合う pattern を選びます。SSH remote-shell はユーザーまたは依頼に関連する docs / runbook が接続先と SSH 手順を示す場合だけ使います。Herdr を使う pattern では local Codex が対象 server 上の適切な workspace / tab / pane を再利用し、なければ task 内容から決めて作成します。配置や命名だけでユーザーを待たず、host / cwd の確認後に作業を始めます。接続に失敗したら作業を止め、報告してユーザーの判断を待ちます。経路や対象 repository / cwd が特定できない場合は必要な情報をユーザーに確認してください。各ファイルに適用場面、役割分担、処理の流れを示す Mermaid 図と、その経路の実行手順を記載しています。

local Herdr pane は `ai-local-<name>`、remote pattern は接続先で確認した hostname を使う `ai-<hostname>-<name>` と、その `-shell<M>` pane を使います。図中の `hostname` は実際の remote hostname に置き換えてください。Herdr の対象確認、workspace と pane の準備、Codex の起動、shell routing、承認・引き継ぎなどの共通手順は [`../SKILL.md`](../SKILL.md) に従ってください。設計根拠と保守契約は [`../SPEC.md`](../SPEC.md) を参照してください。

既存の shell pane を使う場合は、agent の初回指示や確認コマンドを送る前に [入力前の状態確認](../SKILL.md#既存の-shell-pane-への入力前に状態を確認する) を適用します。agent には [初回 prompt](../SKILL.md#初回-prompt) で照合先 hostname と cwd を渡し、両方の一致を確認してから作業を依頼します。中断後に残りの作業へ進む前は [再開時の照合](../SKILL.md#再開時の照合) を行います。

## Index

| パス | 役割 |
| --- | --- |
| [`local-shell.md`](./local-shell.md) | pane の維持・可視性・対話操作など local Herdr pane を使う理由がある場合に、`ai-local-<name>` pane から SSH せず作業する |
| [`ssh-remote-shell.md`](./ssh-remote-shell.md) | 指示された SSH 手順で接続し、hostname を含む pane 名で remote host 上の作業をする |
| [`remote-machine-shell.md`](./remote-machine-shell.md) | 登録済み Herdr machine profile を使い、local Codex が remote Herdr の shell pane を直接使う |
| [`remote-machine-agent.md`](./remote-machine-agent.md) | 対応する remote Herdr profile があるとき、remote machine 上の agent が計画・実装・確認を行う |
