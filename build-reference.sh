#!/bin/sh
# muse リポジトリのリファレンス HTML を muse/reference/ の下に取り込む
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone --depth 1 -q https://github.com/skt001/muse.git "$tmp/muse"
mkdir -p muse/reference
rm -rf muse/reference/ukadoc muse/reference/irc muse/reference/irc-bot muse/reference/gadget muse/reference/license muse/reference/nesdev muse/reference/encoding
cp -R "$tmp/muse/ukadoc/ukadoc-reference" muse/reference/ukadoc
cp -R "$tmp/muse/irc/irc-reference" muse/reference/irc
cp -R "$tmp/muse/irc/irc-bot-reference" muse/reference/irc-bot
cp -R "$tmp/muse/gadget/gadget-reference" muse/reference/gadget
cp -R "$tmp/muse/license/license-reference" muse/reference/license
cp -R "$tmp/muse/nesdev/nesdev-reference" muse/reference/nesdev
cp -R "$tmp/muse/encoding/encoding-reference" muse/reference/encoding
