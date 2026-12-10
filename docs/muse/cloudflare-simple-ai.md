---
title: Cloudflare Simple AI
---

# Cloudflare Simple AI (custom.cloudflare-simple-ai)

## 目的

自作のリレー Worker 経由で Workers AI の無料枠を使い、要約や分類、下書きのような委任サブタスクを外部モデルに処理させるため。

## 起動条件

- Workers AI リレー (ai.skt001.workers.dev) を使って、無料の Workers AI 枠で OpenAI 互換のチャット補完を行うとき
- 委任サブタスクに無料モデルを使うとき

## 内容

- 接続先は自作のリレー Worker で、OpenAI 互換の POST /v1/chat/completions。登録やサインインは要らない。API キーにはメールアドレス形式の文字列を使い、呼び出し側の識別に使う。本物のパスワードやトークンをキーに使わない
- ヘルパー client.py に models と chat があり、何も保存しない。models の応答は常に空のリストで、モデル名は Worker 側に無い。モデルは「@cf/」接頭辞付きで指定し、接頭辞のない名前と、メッセージ合計4,096文字を超える依頼は実行前に弾かれる。ストリーミングには対応しない
- 動作するモデルは、llama-3.3-70b-instruct-fp8-fast、llama-4-scout-17b-16e-instruct、gpt-oss-120b、gpt-oss-20b、qwen3.8-27b、glm-4.7-flash、gemma-4-26b-a4b-it。deepseek-v4.1-flash-1017 は無料プランでは使えない。gpt-oss 系などは max_tokens を小さくすると内容が空で返る場合があり、大きめに取る
- 枠はアカウントの無料 Workers AI 枠 (1日10,000 Neurons、09:00 JST にリセット) を引く。レート制限は IP とキーの組で60秒に30リクエスト
- エラーの読み方は、400 は依頼の不正 (直してから送る)、429 はレート制限 (60秒待つ)、502 の ai_error は Workers AI 側の失敗で枠切れが多い (リセットまで止める)、403 の 1010 は Cloudflare の署名拒否 (ヘルパー独自の User-Agent が出ているか確認する)

## 参照

- Workers AI のモデルカタログ: https://developers.cloudflare.com/workers-ai/models/index.md
- リレーのページ (モデル一覧): https://ai.skt001.workers.dev/
