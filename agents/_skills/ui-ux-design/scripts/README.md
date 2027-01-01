# 検索・生成スクリプト

Python の実行ファイルは上流を基にし、ローカル名称を `ui-ux-design` に合わせています。データは隣接する [`../data/`](../data/README.md) から読み込みます。`design_system.py` はプロジェクトごとの保存をプロセス間ロックで直列化し、master / token の部分更新を避ける保護と、外部 writer との競合を `partial` として報告する処理を加えています。`tests/` の上流テストは保守用です。上流リポジトリ全体の構成や、同梱していない補助スクリプトに依存するテストは、単独配置では skip します。skill 内のコードとデータだけで実行できるテストはそのまま使えます。

## Index

| パス | 役割 |
| --- | --- |
| [`core.py`](./core.py) | CSV カタログの BM25 検索処理 |
| [`design_system.py`](./design_system.py) | 複数の検索結果からデザインシステムを組み立てる |
| [`preview.py`](./preview.py) | 生成したデザインシステムの HTML プレビュー |
| [`reasoning_contract.py`](./reasoning_contract.py) | 推論ルールの形式検査と適用 |
| [`search.py`](./search.py) | domain、stack、design system の CLI 入口 |
| [`tests/`](./tests/README.md) | 上流の Python テスト群 |
| [`validate_data.py`](./validate_data.py) | 検索データの整合性検査 |
