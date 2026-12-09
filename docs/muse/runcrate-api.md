---
title: Runcrate API
---

# Runcrate API (custom.runcrate-api)

## 目的

Runcrate の無料枠のモデルを OpenAI 互換の API で呼び、コストをかけずに委任サブタスクを外部モデルに処理させるため。

## 起動条件

- Runcrate の推論 API を、OpenAI 互換のチャット補完として委任サブタスクに使うとき

## 内容

- 接続先は https://api.runcrate.ai/v1 で、OpenAI 互換。キーは Runcrate のワークスペースで発行し、Muse の安全な登録フローで登録する。無料枠はダッシュボードでの GitHub 連携で有効になる
- ヘルパー client.py に models と chat がある。モデル一覧には無料枠の印 (free_tier) が付いたものがあり、対象は DeepSeek V4.1 Flash (とその1017版)、GLM 5.3、GLM 5.3 Flash、gpt-oss 120B、Qwen3.8 Flash
- 渡せるのはメッセージのテキストだけ。ファイルやバイナリを受け付ける口はない。大きなプロンプトは無料にならず、残高がない場合は 413 (free_prompt_too_large) で返る
- 無料利用はワークスペース全体で週単位に数え、月曜 09:00 JST にリセットされる。尽きると 429 (free_allowance_used)。無料リクエストは第三者が提供するため、機密性の高いコードや個人情報はプロンプトに含めない
- 範囲はチャット補完とモデル一覧のみ。GPU ジョブや課金の操作は MCP 側のコネクタ (custom.runcrate) の担当

## 参照

- API リファレンス (チャット補完): https://www.runcrate.ai/docs/api-reference/chat/chat-llm-completion
