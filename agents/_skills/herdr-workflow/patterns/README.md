# Workflow patterns

作業対象に合わせて経路を選びます。localhost 以外の対象でも Herdr を使います。SSH remote-shell はユーザーまたは依頼に関連する docs / runbook が接続先と SSH 手順を示す場合だけ使います。すべての pattern で local Codex が対象 server 上の適切な workspace / tab / pane を再利用し、なければ task 内容から決めて作成します。配置や命名だけでユーザーを待たず、host / cwd の確認後に作業を始めます。接続に失敗したら作業を止め、報告してユーザーの判断を待ちます。経路や対象 repository / cwd が特定できない場合は必要な情報をユーザーに確認してください。各ファイルに適用場面、役割分担、処理の流れを示す Mermaid 図と、その経路の実行手順を記載しています。

local shell は `ai-local-<name>`、remote pattern は接続先で確認した hostname を使う `ai-<hostname>-<name>` と、その `-shell<M>` pane を使います。図中の `hostname` は実際の remote hostname に置き換えてください。Herdr の対象確認、workspace と pane の準備、Codex の起動、shell routing、承認・引き継ぎなどの共通手順は [`../SKILL.md`](../SKILL.md) に従ってください。設計根拠と保守契約は [`../SPEC.md`](../SPEC.md) を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`local-shell.md`](./local-shell.md) | 基本の local 作業。`ai-local-<name>` pane を使い、SSH せず作業する |
| [`ssh-remote-shell.md`](./ssh-remote-shell.md) | 指示された SSH 手順で接続し、hostname を含む pane 名で remote host 上の作業をする |
| [`remote-machine-shell.md`](./remote-machine-shell.md) | 登録済み Herdr machine profile を使い、local Codex が remote Herdr の shell pane を直接使う |
| [`remote-machine-agent.md`](./remote-machine-agent.md) | 対応する remote Herdr profile があるとき、remote machine 上の agent が計画・実装・確認を行う |
