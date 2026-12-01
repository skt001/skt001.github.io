#!/usr/bin/env python3
"""この部屋の作業を mem0 に記憶していくための道具。

使い方:
    ./venv/bin/python mem0_note.py add "記録したい文"
    ./venv/bin/python mem0_note.py search "検索したい内容"

設定は mem0_trial.py と同じ。プロジェクトの user_id は mem0-runcraten。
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
os.environ["NO_PROXY"] = "localhost,127.0.0.1"
os.environ["no_proxy"] = "localhost,127.0.0.1"

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry

from mem0 import Memory

USER_ID = "mem0-runcraten"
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
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    command, text = sys.argv[1], sys.argv[2]
    memory = build_memory()
    if command == "add":
        result = memory.add(text, user_id=USER_ID)
        print(json.dumps(result, ensure_ascii=False))
    elif command == "search":
        found = memory.search(text, filters={"user_id": USER_ID}, top_k=5)
        for item in found.get("results", []):
            print(f"- {item.get('memory')} (score={item.get('score'):.3f})")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
