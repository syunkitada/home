# Herdr workflow

ローカル Herdr を窓口にして local / remote の作業を行う skill です。Herdr を明示されていなくても、shell command を必要とする作業で使います。shell を必要としない説明・相談だけの依頼には使いません。local shell 作業には `ai-local-<name>` / `ai-local-<name>-shell<M>`、remote 作業には確認済み hostname を含む `ai-<hostname>-<name>` / `ai-<hostname>-<name>-shell<M>` の pane 名を使います。`<name>` は role 名、作業名、目的などの短い識別子です。remote label の `<hostname>` には実際に確認した hostname を入れます。対話型 Codex は `codex --no-daemon` で起動し、最初の prompt で担当 shell pane を指定します。workspace は独立して完了・レビュー・再開できる作業単位ごとに作り、同じ作業の agent は別 tab に置きます。作業 shell は local shell、SSH 接続した remote host、登録済み Herdr machine を通じて利用する remote host の pattern に分け、実行先と操作経路を明確にします。

## 使い方

基本作業は local-shell / remote-shell を対象に合わせて選びます。手順書に沿う作業と localhost 以外を対象にする作業は Herdr pane 経由で行います。SSH remote-shell はユーザーの指示または依頼に関連する docs / runbook に接続先と手順がある場合だけ使います。SSH の指示がなく、対象に対応する remote Herdr profile が設定済みなら、local Codex が shell pane を直接使う場合は remote-machine-shell、remote Codex agent に作業を依頼する場合は remote-machine-agent を使います。どの経路も確認できなければ、ユーザーに接続経路を確認します。接続に失敗した場合は状況を報告してユーザーの判断を待ちます。共通規則は [SKILL.md](./SKILL.md)、選んだ経路の詳しい実行手順は対応する pattern 文書を参照してください。パターン別の適用場面と図は [patterns/](./patterns/README.md)、設計上の決定、保守契約、外部仕様の参照先は [SPEC.md](./SPEC.md) を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | local / remote shell の実行手順、Codex の起動 option と初回 prompt、対象制限、命名、agent orchestration、承認・引き継ぎ手順 |
| [`SPEC.md`](./SPEC.md) | 合意した設計、公開契約、外部参照と採用内容、保守方針 |
| [`patterns/`](./patterns/README.md) | 適用場面と Mermaid 図を含む workflow pattern ごとの説明 |
