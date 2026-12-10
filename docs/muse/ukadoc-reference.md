---
title: ukadoc-reference
---

# ukadoc-reference

## 目的

伺かの仕様を、推測ではなく UKADOC 原稿そのものに当たって確かめるため。原稿を項目ごとに引きやすい形で手元に置き、確認のたびに外部サイトへ行かなくて済むようにする。

## 起動条件

- さくらスクリプトやイベント、設定ファイル、ファイル構成、規格など、伺かの仕様を確認するとき

## 内容

- UKADOC の Markdown 原稿の全1941項目（トップページ、ファイル構成、設定ファイル、さくらスクリプト、プロパティシステム、SHIORI Event、SHIORI Event（外部）、SHIORI Resource、PLUGIN Event、規格、HowTo、その他、移行メモ）を、項目ごとに「書式／引数・Reference／説明／使用例／関連項目」へ再構成して同梱したリファレンス
- 引き方は、まず reference/INDEX.md で項目名を検索し、分類を確認してから、分類ファイル内の項目名の見出しを読む。ファイル名のスラッグではなく、項目名そのもので検索する。項目の末尾には原稿パスが示されている
- 回答では、項目名と根拠（Reference の番号、既定値、対応ベースウェア、記述例）を原稿の記述どおりに示す
- 同梱リファレンスに無い仕様は補わない。推測で引数や Reference、対応ベースウェアを足さず、原稿に記述例が無い項目では例を作らない。同梱範囲外は原稿からリンクされた外部サイトの本文のみで、その場合は正本を案内する
- 出典は UKADOC project「UKADOC」、ライセンスは CC BY 4.0。引用・転載・改変の際は、原著作者として UKADOC project を表示する

## 参照

- 同梱リファレンスとスキルの実物: https://github.com/skt001/muse/tree/main/ukadoc
- UKADOC 正本: https://ukatech.shillest.net/ukadoc-spec/
- ライセンス (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/deed.ja
