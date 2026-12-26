# task-context のスクリプト

タスク記録の運用を補助するスクリプトを置きます。

## Index

| パス | 役割 |
| --- | --- |
| [rename-chat.py](./rename-chat.py) | 現在の Codex チャット名を親タスクフォルダ名に揃える。子フォルダのパスも指定できる |
| [test_rename_chat.py](./test_rename_chat.py) | 一時フォルダで親タスクの判定を検証する回帰テスト |

日付に見える子フォルダ名は、親の `## TODO` から子の `task.md` へのリンクで確認します。配置が曖昧な場合は `python3 scripts/rename-chat.py --parent-folder <親フォルダ>` で対象を明示します。

## テスト

このスキルのディレクトリで `python3 scripts/test_rename_chat.py` を実行します。
