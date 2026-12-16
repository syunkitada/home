# herdrdev/herdr 調査ノート

> これはローカル skill の設計に使う調査ノートです。外部リポジトリは実行時依存ではありません。

## 対象と調査時点

| 項目 | 内容 |
| --- | --- |
| 対象 | [`herdrdev/herdr`](../../_repos/herdrdev_herdr/) |
| 取得元 | <https://github.com/herdrdev/herdr.git> |
| 調査日 | 2026-11-23 |
| revision | `master` |
| commit | `e8d7d9705a7a2c89cef4dd42079379f05685af87` |
| commit 日 | 2026-11-20 |
| commit subject | `fix: retry interrupted handoff reads; reap pane shells in 500+ pane sessions (#6107)` |
| 作業ツリー | 固定 commit を checkout した clean な snapshot |

この環境では `mygit` コマンドを利用できなかったため、公式 repository 全体を `git clone` し、上記 commit を detached checkout して `_repos/` に配置しました。manifest と lock は既存の `mygit` 形式に合わせて追加しています。`_repos/` は `.gitignore` 対象です。

## 参照したファイル

| パス | 確認した内容 |
| --- | --- |
| [`skills/herdr/SKILL.md`](../../_repos/herdrdev_herdr/skills/herdr/SKILL.md) | `HERDR_ENV=1` 要件、CLI の確認方法、ID と machine profile の扱い、agent 操作、pane 上の shell 操作、blocked/timeout 時の手順 |
| [`docs/next/website/src/content/docs/concepts.mdx`](../../_repos/herdrdev_herdr/docs/next/website/src/content/docs/concepts.mdx) | workspace / tab / pane / agent / session の概念、agent の状態、pane の永続性 |
| [`docs/next/website/src/content/docs/agent-automation.mdx`](../../_repos/herdrdev_herdr/docs/next/website/src/content/docs/agent-automation.mdx) | pane と agent の操作面の区別、pane command、agent prompt、状態確認と再試行 |
| [`docs/next/website/src/content/docs/connecting-machines.mdx`](../../_repos/herdrdev_herdr/docs/next/website/src/content/docs/connecting-machines.mdx) | 保存済み SSH machine profile、リモート server、認証・接続失敗時の扱い |
| [`docs/next/website/src/content/docs/cli-reference.mdx`](../../_repos/herdrdev_herdr/docs/next/website/src/content/docs/cli-reference.mdx) | workspace/tab/pane/agent CLI、作成時の ID、rename、pane input、remote `--machine` |
| [`src/app/api/workspaces.rs`](../../_repos/herdrdev_herdr/src/app/api/workspaces.rs)、[`src/cli/workspace_bindings.rs`](../../_repos/herdrdev_herdr/src/cli/workspace_bindings.rs)、[`src/cli/tab_bindings.rs`](../../_repos/herdrdev_herdr/src/cli/tab_bindings.rs)、[`src/cli/pane.rs`](../../_repos/herdrdev_herdr/src/cli/pane.rs) | 新規 workspace/tab/pane の作成・label 指定の範囲 |
| [`src/api/schema/workspaces.rs`](../../_repos/herdrdev_herdr/src/api/schema/workspaces.rs)、[`src/api/schema/tabs.rs`](../../_repos/herdrdev_herdr/src/api/schema/tabs.rs)、[`src/api/schema/panes.rs`](../../_repos/herdrdev_herdr/src/api/schema/panes.rs)、[`src/cli.rs`](../../_repos/herdrdev_herdr/src/cli.rs) | list response が返す metadata と JSON 出力形式 |

## 追加確認

2026-12-16 に同じ固定 commit の CLI reference と Herdr skill を再確認した。machine profile には profile ID、label、SSH target、remote session、enabled state が含まれるため、ローカル workflow では ID、label、enabled state だけを選別に使う。pane の分割方向を決める `pane layout` response には同じ tab の複数 pane の情報が含まれるため、確認済み `ai-` pane の `rect.width` と `rect.height` だけを抽出して使う。upstream skill は Herdr の明示指定を起動条件とするが、この repository では shell command を必要とする作業全般へ適用する方針を採る。

## 採用した内容

- workspace、tab、pane は配置を管理し、pane command は通常の terminal process を操作する。recognized agent の prompt と状態は agent command で扱う。
- CLI が返す ID を取得して使う。ID と live agent name は Herdr server ごとの範囲で解決し、表示 label を識別子として使わない。
- remote 操作は保存済みの enabled machine profile を全 remote command に付ける。両端の Herdr が forwarding に対応し、remote server が稼働・互換であることを前提にする。TUI で machine を選択しても、実行中 pane の CLI context は切り替わらない。
- `pane run` / `pane read` / `pane wait-output` は shell pane の操作に、`agent prompt` / `agent read` / `agent wait` / `agent send-keys` は agent の操作に使う。
- `agent prompt` は blocked agent には送れない。blocked 内容を調べ、意図に応じた応答を選ぶ。timeout や接続失敗後は状態を再確認し、prompt や mutation を盲目的に再送しない。
- `workspace create` は初期 tab と root pane を同時に作るが、workspace create / tab create / pane split には root pane label を設定する引数がない。新規作成後に ID で pane rename が必要なため、ローカル運用では「作成レスポンスの ID を使った即時 rename のみ」を ai-prefix 初期化例外として明示した。
- workspace / tab / pane list は label と ID 以外に focus、件数、cwd、agent state、session 情報、tokens なども返す。skill では許可した ID / label / 所属関係だけを出力するよう list response の事前 filtering を要求する。
- Herdr CLI の machine forwarding は interactive attachment や local configuration management を転送しない。認証や pane への対話入力は人が Herdr UI から引き継ぐ。

## 未確認事項

- 利用者の local / remote Herdr binary の実バージョンと machine forwarding capability。
- 保存済み remote profile、SSH 認証、remote Herdr server の稼働状態。
- 各 remote machine の zsh startup が `HERDR_ENV=1` と Herdr CLI を agent pane に提供するか。
- Codex の approval UI が使う具体的なキー配列。実行時に表示された UI を読んで判断し、固定キーを推測しない。
