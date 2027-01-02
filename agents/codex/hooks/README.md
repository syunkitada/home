# Codex hooks

Codex のライフサイクル hook スクリプトを配置します。[`../../setup.sh`](../../setup.sh) の `codex` は、このディレクトリ直下の `*.sh` を `CODEX_HOME/hooks/` へシンボリックリンクします。

`Stop` hook は Codex のターン終了時に実行されます。Codex の意味的な成功・失敗を判定するイベントではないため、中断や通常終了を含めて通知されます。また、Codex の `/hooks` 画面で初回の hook trust review が必要です。

`PostModelRequest` hook は `mycodex-token-collector` をPATHから起動します。実行前にmyaitoolboxリポジトリの独立moduleからcollectorをインストールしてください。

```bash
cd ~/workspaces/myaitoolbox/agenttools/mycodex-token-collector
go install ./cmd/mycodex-token-collector
```

CodexプロセスのPATHにGoのbin directoryを含めてください。hookはtoken count・session識別情報・model/statusだけをローカルstateへ保存し、会話本文やエラー本文は保存しません。新規・変更hookはCodexの `/hooks` でreview/trustしてください。保存形式、保持期間、確認方法はmyaitoolboxリポジトリの `agenttools/mybox/docs/codex-token-usage.md` を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`notify_myntfy.sh`](./notify_myntfy.sh) | Codex の `Stop` hook から、タスク完了を `myntfy` で通知 |
