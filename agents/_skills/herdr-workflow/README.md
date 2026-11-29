# Herdr workflow

ローカル Herdr を窓口にして、`ai-<any>` / `ai-<any>-shell<M>` の pane 名で local / remote の作業を行う skill です。`<any>` は role 名に限らない任意の短い識別子です。対話型 Codex は `codex --no-daemon` で起動し、最初の prompt で担当 shell pane を指定します。workspace は独立して完了・レビュー・再開できる作業単位ごとに作り、同じ作業の agent は別 tab に置きます。作業 shell は local machine 上でも SSH 接続中の remote machine 上でも使えます。

## 使い方

local shell / SSH shell を local Codex が操作する場合も、remote Herdr 上の Codex agent を指揮する場合も [SKILL.md](./SKILL.md) の手順に従ってください。設計上の決定、保守契約、外部仕様の参照先は [SPEC.md](./SPEC.md)、workflow の背景と図は [proposal.md](./proposal.md) にあります。

## Index

| パス | 役割 |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | local / remote shell の実行手順、Codex の起動 option と初回 prompt、対象制限、命名、agent orchestration、承認・引き継ぎ手順 |
| [`SPEC.md`](./SPEC.md) | 合意した設計、公開契約、外部参照と採用内容、保守方針 |
| [`proposal.md`](./proposal.md) | 目的、workflow 図、合意済みの運用パターン |
