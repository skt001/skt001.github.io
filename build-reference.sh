#!/bin/sh
# muse リポジトリのリファレンス HTML を muse/reference/ の下に取り込む
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone --depth 1 -q https://github.com/skt001/muse.git "$tmp/muse"
mkdir -p muse/reference
rm -rf muse/reference/ukadoc muse/reference/irc muse/reference/irc-bot
cp -R "$tmp/muse/ukadoc/ukadoc-reference" muse/reference/ukadoc
cp -R "$tmp/muse/irc/irc-reference" muse/reference/irc
cp -R "$tmp/muse/irc/irc-bot-reference" muse/reference/irc-bot
