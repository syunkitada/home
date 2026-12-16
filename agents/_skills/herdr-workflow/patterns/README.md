# Workflow patterns

基本作業では local-shell / remote-shell を対象に合わせて選びます。local の手順書に沿う作業は local-shell の Herdr pane で行います。localhost 以外を対象にする作業でも Herdr を使います。SSH remote-shell はユーザーの指示または依頼に関連する docs / runbook に接続先と SSH 手順がある場合だけ使います。SSH の指示がなく、対象に対応する Herdr machine profile が登録済みなら、local Codex が remote Herdr の shell pane を直接使う場合は remote-machine-shell、remote Codex agent に作業を依頼する場合は remote-machine-agent を使います。接続に失敗したら作業を止め、報告してユーザーの判断を待ちます。どの経路も確認できない場合は、経路をユーザーに確認してください。各ファイルに適用場面、役割分担、処理の流れを示す Mermaid 図と、その経路の実行手順を記載しています。

local shell は `ai-local-<name>`、remote pattern は接続先で確認した hostname を使う `ai-<hostname>-<name>` と、その `-shell<M>` pane を使います。図中の `hostname` は実際の remote hostname に置き換えてください。Herdr の対象確認、workspace と pane の準備、Codex の起動、shell routing、承認・引き継ぎなどの共通手順は [`../SKILL.md`](../SKILL.md) に従ってください。設計根拠と保守契約は [`../SPEC.md`](../SPEC.md) を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`local-shell.md`](./local-shell.md) | 基本の local 作業。`ai-local-<name>` pane を使い、SSH せず作業する |
| [`ssh-remote-shell.md`](./ssh-remote-shell.md) | 指示された SSH 手順で接続し、hostname を含む pane 名で remote host 上の作業をする |
| [`remote-machine-shell.md`](./remote-machine-shell.md) | 登録済み Herdr machine profile を使い、local Codex が remote Herdr の shell pane を直接使う |
| [`remote-machine-agent.md`](./remote-machine-agent.md) | 対応する remote Herdr profile があるとき、remote machine 上の agent が計画・実装・確認を行う |
