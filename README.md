# Home

このリポジトリは、自分用の設定・ドキュメントを管理するためのものです。

## Index

| パス | 役割 |
| --- | --- |
| [_archives/](./_archives/) | 過去の環境で使っていた設定や資料を保管します。 |
| [agents/](agents/README.md) | Codexなどのエージェント設定と共通スキルを管理します。`make`とは独立して、必要な設定だけ任意で配置します。 |
| [docs/](docs/README.md) | OSのセットアップ手順や、このリポジトリ自体のドキュメントをまとめています。 |
| [home/](home/README.md) | `$HOME` に配置する設定ファイル群です。 |
| [knowledge/](knowledge/README.md) | 技術知識や運用ノウハウなどの資料をまとめています。 |
| [playground/](playground/README.md) | 設定ファイルの動作を確認するための実験環境です。 |
| [scripts/](scripts/README.md) | セットアップ、チェック、ドキュメント生成用のスクリプト群です。 |
| [.gitignore](.gitignore) | Gitの管理対象外にするファイル・ディレクトリの定義です。 |
| [AGENTS.md](AGENTS.md) | リポジトリで作業するエージェント向けのガイドラインです。 |
| [Makefile](Makefile) | セットアップ、チェック、ドキュメント生成などの入口です。 |

## Initial setup procedures for each OS

- [Setup Windows](docs/env/os/windows/README.md)
- [Setup Ubuntu](docs/env/os/ubuntu/README.md)

`make` でセットアップされる内容とOSごとの差分は [scripts/README.md](scripts/README.md) を参照してください。

Linux共通のセットアップ（Windows WSL1はサポート外）

```bash
$ git clone git@github.com:syunkitada/home.git
$ git clone git@github.com:syunkitada/home_ex.git

$ make
$ make check
```

デフォルトのshellをzshに変更します。

```bash
$ sudo chsh -s $(which zsh) $(whoami)
```

shellを変更したあと、ログインし直してshellが変更されてることを以下のコマンドで確認してください。

```bash
$ echo $SHELL
```

もし、shellが変更されてなかったら、以下のポイントをチェックしてください。

```bash
# 1. /etc/passwd内のshellが変更されているか確認してください。
$ grep $(whoami) /etc/passwd

# 2. shellのセッションが使い回されていないか確認してください。
# もし、以下のような.ssh/configでSSHセッション共有の設定をしているばあいは、セッションを明示的に閉じてから再接続してください。
$ cat .ssh/config
ControlMaster auto
ControlPath ~/.ssh/mux-%n
ControlPersist 3600

# セッションを明示的に閉じるには以下のコマンドを実行してください。
$ ssh -O exit <your ssh host>
```

## macOS setup

Homebrewをインストールし、`brew` コマンドを実行できる状態で、リポジトリを `~/home` に配置してから実行してください。

```bash
$ make
$ make check
```

## About home_ex directory

home_ex ディレクトリをホームディレクトリに配置することで、homeの設定を拡張することができます。

この仕組みは、プライベート開発環境や会社用開発環境など複数の環境の設定を分けて管理できるようにするための仕組みです。

```bash
$ git clone <your external respository> ~/home_ex
```

以下のファイルがサポートされています。

```bash
home_ex/
  xdgconfig/
    confrc <-- The configuration files for overriding ./scripts/confrc
    zsh/  <-- The configuration files are loaded by zsh
      *.zsh
    nvim/  <-- The configuration files are loaded by nvim
      *.vim
```

## agents のセットアップ方針

[`agents/`](agents/README.md) は、Codexなどのエージェント設定や共通スキルを管理します。会社で推奨される設定など、利用環境ごとに採用する内容が異なるため、`make`には組み込まず、`make`から `agents/setup.sh` は実行しません。

必要に応じて、[`agents/setup.sh`](agents/setup.sh) で対象を選んで実行してください。

| コマンド | 対象 |
| --- | --- |
| `./agents/setup.sh skills` | 共通スキルだけを配置します。Codex CLIのインストール・更新は行いません。 |
| `./agents/setup.sh codex` | Codex CLIをインストール・更新し、Codex設定を配置します。 |
| `./agents/setup.sh all` | Codex CLI、Codex設定、共通スキルをセットアップします。 |

詳しい配置対象や設定方法は [agents/README.md](agents/README.md) を参照してください。
