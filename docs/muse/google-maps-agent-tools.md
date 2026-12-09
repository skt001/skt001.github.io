---
title: Google Maps Agent Tools
---

# Google Maps Agent Tools (custom.google-maps-agent-tools)

## 目的

場所の検索、ルート計算、天気の取得を、Google 公式のエージェントツールで行い、出典のある情報を判断材料にするため。

## 起動条件

- Google Maps の場所検索、ルート沿い検索、ルート計算、天気、名称や Maps URL の解決を、Google 公式のエージェントツールで行うとき

## 内容

- 接続先は Google 公式の Maps 向けツールセット (旧 Maps Grounding Lite) のホスト型 MCP サーバー https://mapstools.googleapis.com/mcp
- キーの用意は、Google Cloud プロジェクトで API を有効化し、API キーを発行して登録する。試作用の Maps Demo Key (クレジットカード不要、Cloud プロジェクト不要、日次上限あり、課金なし) でも使える。本番キーはプロジェクトとキーの両方で API の有効化が要る
- 認証は API キーを X-Goog-Api-Key ヘッダーで送る。登録は Muse の安全な接続フローで行い、ヘルパー client.py が list-tools と call-tool を担う
- 使えるツールは読み取り専用の6つ。search_places (textQuery、任意で location_bias、language_code、region_code、page_size、include_extended_details)、lookup_weather (location)、compute_routes (origin と destination)、search_along_route (textQuery)、resolve_names (queries)、resolve_maps_urls (urls)
- 料金はリクエストの SKU に従う。Essentials は月10,000件まで無料で以降1,000件あたり $7、Pro は月5,000件まで無料で以降 $14。Pro の選択肢 (page_size が5超、include_extended_details、search_along_route) を使うとそのリクエストは Pro として数えられるので、利用者が深さを求める場合に限る
- Maps のコンテンツには帰属表示が付く。応答が返す出典を示し、会話を超えて保存しない

## 参照

- 公式ドキュメント: https://developers.google.com/maps/ai/maps-experience-agent-tools
