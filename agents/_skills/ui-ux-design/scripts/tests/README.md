# 上流テスト

このディレクトリには上流 skill の保守テストを含みます。上流リポジトリ全体や同梱していない補助スクリプトを必要とするテストには、単独 skill 配置では skip する条件を加えています。ファイル名は主な確認対象を示します。

## Index

| パス | 役割 |
| --- | --- |
| [`fixtures/`](./fixtures/README.md) | カタログ更新・検索関連性のテスト入力と基準データ。詳細は `fixtures/README.md` を参照 |
| [`test_ambient_motion.py`](./test_ambient_motion.py) | モーションプリセット |
| [`test_ansi_display_width.py`](./test_ansi_display_width.py) | ANSI 端末表示幅 |
| [`test_catalog_refresh.py`](./test_catalog_refresh.py) | カタログ更新 |
| [`test_catalog_summary_line_endings.py`](./test_catalog_summary_line_endings.py) | カタログ要約の改行形式 |
| [`test_chinese_script_locale.py`](./test_chinese_script_locale.py) | 中国語ロケール |
| [`test_cjk_search_aliases.py`](./test_cjk_search_aliases.py) | CJK 検索エイリアス |
| [`test_core.py`](./test_core.py) | コア検索 |
| [`test_core_data_quality.py`](./test_core_data_quality.py) | コアデータ品質 |
| [`test_data_contracts.py`](./test_data_contracts.py) | データ契約 |
| [`test_design_system_density.py`](./test_design_system_density.py) | デザインシステム密度 |
| [`test_design_system_mode.py`](./test_design_system_mode.py) | デザインシステムの配色モード |
| [`test_design_system_preview.py`](./test_design_system_preview.py) | デザインシステムのプレビュー |
| [`test_design_system_stack.py`](./test_design_system_stack.py) | stack 固有のデザイン出力 |
| [`test_design_system_tokens.py`](./test_design_system_tokens.py) | デザイントークン |
| [`test_detect_page_type.py`](./test_detect_page_type.py) | ページ種別の判定 |
| [`test_form_error_handling.py`](./test_form_error_handling.py) | フォームエラーの扱い |
| [`test_ime_composition.py`](./test_ime_composition.py) | IME 入力中のキー操作 |
| [`test_map_guidance.py`](./test_map_guidance.py) | 地図 UI ガイド |
| [`test_map_product_types.py`](./test_map_product_types.py) | 地図関連の製品種別 |
| [`test_missing_data_files.py`](./test_missing_data_files.py) | データファイル欠落時の扱い |
| [`test_native_desktop_stack_freshness.py`](./test_native_desktop_stack_freshness.py) | デスクトップ stack 情報の鮮度 |
| [`test_persist_slug.py`](./test_persist_slug.py) | 保存先 slug |
| [`test_portuguese_search_aliases.py`](./test_portuguese_search_aliases.py) | ポルトガル語検索エイリアス |
| [`test_query_contract_order.py`](./test_query_contract_order.py) | 検索クエリ契約の順序 |
| [`test_relevance_evaluator.py`](./test_relevance_evaluator.py) | 検索関連性評価 |
| [`test_rtl_support.py`](./test_rtl_support.py) | RTL 対応 |
| [`test_search_cli_options.py`](./test_search_cli_options.py) | 検索 CLI オプション |
| [`test_skill_script_paths.py`](./test_skill_script_paths.py) | skill 配置時のスクリプトパス |
| [`test_style_taxonomy.py`](./test_style_taxonomy.py) | スタイル分類 |
| [`test_text_layout_resilience.py`](./test_text_layout_resilience.py) | テキストレイアウトの崩れにくさ |
| [`test_web_stack_freshness.py`](./test_web_stack_freshness.py) | Web stack 情報の鮮度 |
