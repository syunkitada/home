# Ctrl+矢印をZshの行編集に割り当て、単語単位で移動する。
# ブラウザ上のターミナルでも使える。Option+B (Alt+B) / Option+F (Alt+F) の
# デフォルトの割り当ても引き続き利用できる。
# Ctrl+Right: 次の単語へ
bindkey '^[[1;5C' forward-word

# Ctrl+Left: 前の単語へ
bindkey '^[[1;5D' backward-word
