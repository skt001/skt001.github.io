#!/usr/bin/env python3
"""Runcrate API の埋め込みエンドポイントが使えるかを確認する小さな検証。

認証は custom.runcrate-api と同じサロゲート方式。キーの実値は扱わない。
"""
import json
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

BASE = "https://api.runcrate.ai/v1"
PROVIDER = "custom.runcrate-api"
HOST = "api.runcrate.ai"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def main():
    model = sys.argv[1] if len(sys.argv) > 1 else "BAAI/bge-m3"
    body = {"model": model, "input": "テスト用の短い文です。"}
    request = urllib.request.Request(
        BASE + "/embeddings",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    add_surrogate_to_request(request, PROVIDER, allowed_hosts=[HOST])
    opener = urllib.request.build_opener(NoRedirect())
    try:
        with opener.open(request, timeout=120) as response:
            result = json.loads(response.read().decode())
    except urllib.error.HTTPError as error:
        detail = error.read().decode(errors="replace")[:500]
        print(f"HTTP {error.code}: {detail}")
        return 1
    data = result.get("data", [])
    if data and "embedding" in data[0]:
        print(f"OK model={model} dims={len(data[0]['embedding'])} usage={result.get('usage')}")
        return 0
    print(f"unexpected response: {json.dumps(result)[:500]}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
