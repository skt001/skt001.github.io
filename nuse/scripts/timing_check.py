import time, sys
sys.path.insert(0, ".")
from mem0_trial import build_memory

t0 = time.time()
m = build_memory()
print(f"初期化（モデル読み込み込み）: {time.time()-t0:.1f}s")

t0 = time.time()
r = m.search("データベースには何を採用した？", filters={"user_id": "dev-trial"}, top_k=3)
print(f"検索1回: {time.time()-t0:.1f}s, hits={len(r.get('results', []))}")

t0 = time.time()
r = m.add([{"role": "user", "content": "プロジェクトXのテストは pytest で書くことにしました。"},
           {"role": "assistant", "content": "了解です。pytest で進めます。"}], user_id="dev-trial")
print(f"追加1件（LLM抽出込み）: {time.time()-t0:.1f}s")
