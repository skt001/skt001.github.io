---
title: Orcarouter
---

# Orcarouter (custom.orcarouter)

## 目的

OrcaRouter の無料枠のモデルを OpenAI 互換の API で呼び、コストをかけずに委任サブタスクを外部モデルに処理させるため。

## 起動条件

- OrcaRouter を、OpenAI 互換のチャット補完に使うとき

## 内容

- 接続先は https://api.orcarouter.ai/v1 で、OpenAI 互換のモデルルーター。OpenRouter (openrouter.ai) とは別のサービス
- キーは OrcaRouter のアカウントで発行し、Muse の安全な登録フローで登録する。認証は Bearer。ヘルパー client.py に models と chat がある
- モデルにはルーター側の orcarouter/auto と orcarouter/free のほか、各社のモデルがあり、ID が -free で終わる無料枠のものがある。無料枠の資格には GitHub アカウントの連携が関係し、無料枠は容量が限られていて 429 (free_rate_limited) が返る場合がある
- 使う前に models でモデルの状態を確認する

## 参照

- API リファレンス: https://docs.orcarouter.ai/api-reference/chat/create-a-chat-completion
