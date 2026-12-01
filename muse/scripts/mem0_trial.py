#!/usr/bin/env python3
"""mem0 試運転：記憶の追加と検索が通るかを確認する。

- LLM（事実の抽出）：Runcrate API の無料チャットモデル（OpenAI 互換）
- 埋め込み：fastembed のローカルモデル（多言語 MiniLM、日本語対応）
- ベクトルストア：Qdrant ローカル（このフォルダの data/ の中）
- 認証はサロゲート方式で、キーの実値は扱わない
"""
import json
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

os.environ.setdefault("FASTEMBED_CACHE_PATH", str(DATA_DIR / "fastembed_cache"))
os.environ.setdefault("MEM0_TELEMETRY", "false")
# この VM の no_proxy には括弧なし IPv6（::1）が含まれ、httpx が URL パターンの
# 解析で落ちる。プロキシ自体は残し、no_proxy だけ安全な値に置き換える。
os.environ["NO_PROXY"] = "localhost,127.0.0.1"
os.environ["no_proxy"] = "localhost,127.0.0.1"

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry

from mem0 import Memory

LLM_MODEL = os.environ.get("MEM0_TRIAL_LLM", "zai-org/GLM-5.3-Flash")
EMBED_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def build_memory() -> Memory:
    surrogate = dynamic_credential_entry("custom.runcrate-api")["surrogate"]
    config = {
        "llm": {
            "provider": "openai",
            "config": {
                "model": LLM_MODEL,
                "api_key": surrogate,
                "openai_base_url": "https://api.runcrate.ai/v1",
            },
        },
        "embedder": {
            "provider": "fastembed",
            "config": {"model": EMBED_MODEL, "embedding_dims": 384},
        },
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "collection_name": "mem0_trial",
                "path": str(DATA_DIR / "qdrant"),
                "embedding_model_dims": 384,
            },
        },
        "history_db_path": str(DATA_DIR / "history.db"),
    }
    return Memory.from_config(config)


def main():
    memory = build_memory()
    user_id = "dev-trial"

    conversations = [
        [
            {"role": "user", "content": "プロジェクトXのデータベースには PostgreSQL を採用しました。pgvector が使えるのが理由です。"},
            {"role": "assistant", "content": "了解です。PostgreSQL と pgvector で進めます。"},
        ],
        [
            {"role": "user", "content": "プロジェクトXのデプロイ先は deskmini に決めました。常駐サービスは systemd で管理します。"},
            {"role": "assistant", "content": "承知しました。deskmini に systemd で常駐させます。"},
        ],
    ]
    for conv in conversations:
        result = memory.add(conv, user_id=user_id)
        print("ADD:", json.dumps(result, ensure_ascii=False)[:400])

    for query in ("データベースには何を採用した？", "デプロイ先はどこ？"):
        found = memory.search(query, filters={"user_id": user_id}, top_k=3)
        print(f"SEARCH {query}")
        for item in found.get("results", []):
            print("  -", item.get("memory"), f"(score={item.get('score'):.3f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
