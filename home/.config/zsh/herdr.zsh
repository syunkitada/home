# Herdr command completion
if command -v herdr >/dev/null 2>&1; then
	source <(herdr completion zsh)
	compdef _herdr herdr
fi

# Herdr の AI skill は、操作コマンドを実行する前に HERDR_ENV=1 を確認する。
# この zsh から起動した AI が herdr コマンドを使えるように設定する。
# 参考: https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md
#
# このシェルから Herdr 自体を起動するときは、先に環境変数を解除する。
# 設定したままだと、Herdr がネスト起動だと誤認することがある。
#   unset HERDR_ENV
export HERDR_ENV=1
