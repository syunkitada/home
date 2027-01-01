# UI/UX Design

Next Level Builder の UI/UX skill を、このリポジトリで利用できるように配置したものです。ローカル skill ID は `ui-ux-design` です。`SKILL.md` は上流の適用条件と検索手順を保って日本語化し、題材に沿ったデザイン計画、依頼タイプ別の手順、画面文言、スクリーンショットを使う視覚確認、必要な場合だけプロジェクト設計コンテキストを残す指針を加えています。検索データと参照資料は Next Level Builder の固定コミットからコピーし、参照資料は上流の言語のままです。スクリプトは同コミットを基にローカル名称や単独配置向けテスト条件を調整し、デザインシステム保存の競合対策を加えています。Oil UI と Superdesign からは調査ノートに記録した設計手順の考え方だけを採用しています。

出典ごとのライセンス範囲は [SPEC.md](./SPEC.md) に記録しています。

利用可能にするには、リポジトリルートで `./agents/setup.sh skills` を実行します。Python 3 が必要です。ローカルの保守契約と出典は [SPEC.md](./SPEC.md) を参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | UI/UX 作業の実行時ガイド、検索、依頼タイプ別の進行、デザイン計画、視覚確認、画面文言、必要に応じたプロジェクト設計コンテキストの再利用 |
| [`SPEC.md`](./SPEC.md) | 上流出典、コピー範囲、ライセンス、更新方針 |
| [`licenses/`](./licenses/README.md) | 上流ごとのライセンス本文と適用対象。詳細は `licenses/README.md` を参照 |
| [`data/`](./data/README.md) | 製品、スタイル、色、UX、stack などの検索カタログ |
| [`references/`](./references/README.md) | SKILL.md が参照する詳細ルールと納品前チェック |
| [`scripts/`](./scripts/README.md) | Python の検索・生成処理と上流テスト |
