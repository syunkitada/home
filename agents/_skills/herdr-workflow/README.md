# Herdr workflow

SSH remote host や登録済み Herdr machine 上の shell 作業、および local Herdr pane を使う理由がある作業向けの skill です。通常の local 作業では Codex の shell を使い、pane の維持・可視性・対話操作が必要な場合や利用者が指定した場合だけ local Herdr を使います。Herdr を使う pattern では local Codex が適切な Herdr workspace・tab・pane を再利用し、なければ作成します。pane の名前や配置を選ぶためにユーザーの UI 操作を待ちません。local Herdr pane には `ai-local-<name>` / `ai-local-<name>-shell<M>`、remote 作業には確認済み hostname を含む `ai-<hostname>-<name>` / `ai-<hostname>-<name>-shell<M>` を使います。`<name>` は role 名、作業名、目的などの短い識別子です。remote label の `<hostname>` には実際に確認した hostname を入れます。登録済み machine profile を使う remote Herdr pattern では、その remote Herdr server 上に workspace と pane を用意します。作業 shell は local shell、SSH 接続した remote host、登録済み Herdr machine を通じて利用する remote host の pattern に分け、実行先と操作経路を明確にします。

## 使い方

通常の local 作業では Codex の shell を使い、pane を維持・可視化・対話操作する理由がある場合や利用者が希望した場合に local Herdr pane を使います。SSH remote-shell はユーザーの指示または依頼に関連する docs / runbook に接続先と手順がある場合だけ使います。登録済み remote Herdr profile を使う場合は、作業内容に応じて remote-machine-shell / remote-machine-agent を選びます。Herdr を使う pattern で安全に再利用できる workspace / pane がなければ local Codex が作成し、対象 host / cwd を確認後に依頼された作業を始めます。経路や対象 repository / cwd が特定できない場合は必要な情報を確認します。接続に失敗した場合は状況を報告してユーザーの判断を待ちます。共通規則は [SKILL.md](./SKILL.md)、選んだ経路の詳しい実行手順は対応する pattern 文書を参照してください。パターン別の適用場面と図は [patterns/](./patterns/README.md)、設計上の決定、保守契約、外部仕様の参照先は [SPEC.md](./SPEC.md) を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | local Herdr pane の選択基準、SSH / remote shell の実行手順、Codex の起動 option と初回 prompt、対象制限、命名、agent orchestration、承認・引き継ぎ手順 |
| [`SPEC.md`](./SPEC.md) | 合意した設計、公開契約、外部参照と採用内容、保守方針 |
| [`patterns/`](./patterns/README.md) | 適用場面と Mermaid 図を含む workflow pattern ごとの説明 |
