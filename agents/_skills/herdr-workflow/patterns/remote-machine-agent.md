# Remote machine agent

## 適用場面

対応する saved remote Herdr profile があり、remote host 上の作業に remote Herdr を使う場合に、小さく明確な task を一つの Codex agent で進めます。実際の hostname を `<hostname>` とすると、`ai-<hostname>-main` が計画、実作業、結果の確認を担当し、shell pane は `ai-<hostname>-main-shell1` とします。local Codex は利用者との窓口であり、remote agent への依頼と結果の受け取りを仲介します。図中の `hostname` は接続先で確認した実際の remote hostname に置き換えます。

## 流れ

```mermaid
sequenceDiagram
    actor Human as 利用者
    participant Local as ローカル Codex
    participant Herdr as Remote Herdr
    participant Main as ai-hostname-main Codex
    participant Shell as ai-hostname-main-shell1

    Human->>Local: remote task と対象 machine を指定
    Local->>Herdr: profile、workspace、ai- pane を確認
    Local->>Herdr: shell pane を用意し Codex を起動
    Herdr->>Main: codex --no-daemon と初回 routing 指示
    Local->>Herdr: 初期確認後に作業 prompt を送信
    Herdr->>Main: 作業内容を中継

    loop 作業と結果確認
        Main->>Herdr: shell command を依頼
        Herdr->>Shell: pane run で project command を実行
        Shell-->>Herdr: command output
        Herdr-->>Main: pane 状態と output
    end

    opt 利用者の判断が必要
        Main-->>Herdr: 停止理由を報告
        Herdr-->>Local: 必要な判断を返す
        Local-->>Human: 目的と影響を説明して引き継ぐ
        Human-->>Local: 判断または対応結果
        Local->>Herdr: 確認後に再開
    end

    Main-->>Herdr: 作業結果を報告
    Herdr-->>Local: agent と pane の状態、結果
    Local-->>Human: 完了内容と残作業を報告
```

## 運用

- 小さく明確な作業範囲を一つの agent で扱えるときに選びます。
- `ai-hostname-main` と `ai-hostname-main-shell1` は同じ remote workspace に置きます。起動、初回 prompt、shell pane の確認は [`../SKILL.md`](../SKILL.md) に従います。
- sudo、秘密情報、曖昧な判断が必要になった場合は作業を止め、local Codex 経由で利用者へ引き継ぎます。
