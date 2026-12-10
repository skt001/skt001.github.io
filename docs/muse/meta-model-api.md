---
title: Meta Model API
---

# Meta Model API (custom.meta-model-api)

## 目的

Meta のモデル（Muse Ember など）を OpenAI 互換の API で呼び、委任サブタスクの実行先の選択肢に加えるため。

## 起動条件

- Meta のモデル API を、チャット補完に使うとき (モデル ID の例は muse-ember-1.1)

## 内容

- 接続先は https://api.meta.ai/v1 で、OpenAI 互換。チャット補完のほか Responses と Messages のエンドポイントが Meta から案内されている
- キーの用意は、Meta の開発者向けページ (dev.meta.ai) で API キーを発行し、Muse の安全な登録フローで登録する。課金にはチームの支払い方法の登録が要り、未登録だと認証は通った上で billing_not_configured が返る。支払い方法は dev.meta.ai の billing ページでカードを登録する
- ヘルパー client.py に models と chat があり、認証は登録済みキーを Bearer で送る
- この環境からはそのままでは使えず、ひと工夫が必要だった。実際の委任経路は ember_delegation の側にある
- 料金は期間とプランで変わる。Muse Ember 1.1 は 2026-12-15 (太平洋時間) まで無料と Meta が案内し、以降は従量課金になる

## 参照

- クイックスタート: https://dev.meta.ai/docs/quickstart
- 認証と API キーの作成: https://dev.meta.ai/docs/authentication
