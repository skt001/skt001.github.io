---
title: news-feed
---

# news-feed

## 目的

AI ニュースの新着を、選別も要約も挟まずに、1時間おきにそのまま届けるため。チャットとゴーストの両方に同じ文が届く形にする。

## 起動条件

- 1時間おき

## 内容

- スクリプト news_feed.py が Orange News の日本語 RSS を取得し、まだ届けていない項目だけを、題名・要約・出典と元の URL の形で組み立てる
- 組み立てたテキストは news.txt に上書き保存し、標準出力にも出す。ジョブは標準出力を一字も変えずにチャットへ送るので、news.txt の中身はチャットに届いた文そのものになる。新着が無ければ news.txt は空になり、何も送らない
- 状態は lastnews.txt に書いた「最後に届けた項目の guid」1行だけ。フィードにその項目が無い場合は最新5件を届ける
- 取得や解析に失敗したら、news.txt も lastnews.txt も変えずにエラーの要旨だけを報告する。再試行はしない
- 続けて send_news.py が news.txt の中身を SSTP で伺かゴーストへ送り、応答の1行目を sspalive.txt に書く。その内容が、次回送るかどうかを決める。止まっている間は送らず、状態は成功したときだけ進む
- フィードの内容を自前で要約・選別することはしない
- スクリプトは雛形と私用コピーの二層で、送り先などの個人設定は私用コピー側にだけ書く。参考として雛形を付ける

## 参照

- Orange News 日本語 RSS: https://new.nat6.net/feed/ja.xml
- news_feed.py（雛形）: [files/news_feed.py](files/news_feed.py)
- send_news.py（雛形）: [files/send_news.py](files/send_news.py)
