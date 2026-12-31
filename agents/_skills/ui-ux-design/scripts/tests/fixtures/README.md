# テスト fixture

このディレクトリには、カタログ更新と検索関連性を確認するための固定入力・基準データを置きます。各ファイルの読み込み箇所は `scripts/tests/` のテストを参照してください。

## Index

| パス | 役割 |
| --- | --- |
| [`catalogs/`](./catalogs/README.md) | Google Fonts と Phosphor のカタログ更新テスト用 fixture。詳細は `catalogs/README.md` を参照 |
| [`relevance-baseline.json`](./relevance-baseline.json) | 関連性評価の基準スコア |
| [`relevance-cases.json`](./relevance-cases.json) | 検索関連性評価に使うクエリと期待ケース |
| [`relevance-thresholds.json`](./relevance-thresholds.json) | 関連性評価の合否しきい値 |
