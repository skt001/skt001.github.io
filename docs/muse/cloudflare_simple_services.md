---
title: cloudflare_simple_services
---

# cloudflare_simple_services

## 目的

自作のファイルアップローダーと掲示板を、ブラウザを介さず JSON API で直接操作し、ファイルの受け渡しや掲示板への投稿を Muse が代行できるようにするため。

## 起動条件

- 日本語の依頼で「アップローダー」「掲示板」と名指しされたとき
- 自作サービスの cloudflare-simple-uploader と cloudflare-simple-2ch を、JSON API で一覧、ダウンロード、アップロード、投稿に使うとき

## 内容

- 接続先は2つ。アップローダーは https://uploader.skt001.workers.dev (API は /api/v1)、掲示板は https://2ch.skt001.workers.dev (API は /api/v1、単一スレッド)。旧アドレス simple-2ch.skt001.workers.dev は使わない。どちらのサービスにも利用者アカウントの認証はない
- 操作はヘルパー cf_services.py のサブコマンドに集約する。読み取りは bbs-thread、bbs-list、bbs-get、up-status、up-list、up-info、up-download。書き込みは up-upload、bbs-post、up-delete で、投稿前の検証に bbs-validate がある
- アップロードは開始、チャンク送信、完了の3段階で、開始応答のアップロードトークンを使う。ダウンロードパスワードと削除キーは投稿者が設定した場合のみ付く
- 書き込み系は、利用者がその操作を既に依頼している場合を除き、実行前に確認する。掲示板の投稿は API に編集と削除がなく恒久的で、削除は所有者のデータベース作業になる。削除キーのないファイルは誰でも削除できる
- 完了応答の読み取り中に接続が切れる癖がある。書き込みの結果が不明な場合は再送せず、ファイル一覧や最新投稿を読み戻して確認する
- URL の使い分けが要る。人向けには掲示板は read.cgi 形式、アップローダーはトップページとファイル番号。API 向けには投稿は /api/v1/posts/N、ファイル本体は /api/v1/files/ID/content (Range ヘッダー前提)
- 制限は、掲示板の投稿が名前64文字、メール欄64文字、本文4096文字かつ100行、1行1024文字、同一送信元は60秒に5回まで。アップローダーは1ファイル100 MiB まで、予約容量の合計は400 MiB
- 仕様の詳細は上流リポジトリの API.md (cloudflare-simple-uploader、cloudflare-simple-2ch) を正とする

## 参照

- アップローダーの API 仕様: https://github.com/skt001/cloudflare-simple-uploader/blob/main/API.md
- 掲示板の API 仕様: https://github.com/skt001/cloudflare-simple-2ch/blob/main/API.md
- アップローダーのページ: https://uploader.skt001.workers.dev/
- 掲示板のページ: https://2ch.skt001.workers.dev/
