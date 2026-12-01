import sys
sys.path.insert(0, ".")
from mem0_note import build_memory, USER_ID

entries = [
    "mem0試運転の目的：mem0を短期の開発作業のブーストに使えるか試している。作業一式は ~/workspace/mem0-runcraten/ のフォルダに閉じ込め、作業記録ごとフォルダ単位で持ち出せる形にする。",
    "mem0試運転の形態はライブラリ形に決めた。pip で mem0ai 2.2.1 を venv に入れた。Docker は Muse 環境に入っておらず、VM が入れ替わると消えるため常駐に不向きで不採用にした。",
    "mem0試運転の LLM は Runcrate API の無料モデル GLM-5.3-Flash を使う。埋め込みは Runcrate API が有料だった（402）ため、ローカルの fastembed（多言語 MiniLM、384次元）に切り替えた。",
    "mem0試運転の失敗記録：mem0 リポジトリの全履歴 clone が遅くて停止し、pip に切り替えた。httpx が no_proxy の括弧なし IPv6 表記で落ちる問題は、スクリプト内で no_proxy を安全な値に置き換えて回避した。",
    "mem0試運転の計測結果：記憶の追加は1件約6秒で、ほぼ LLM の抽出時間。検索は0.4秒、初期化は2.7秒。検索スコアは低めで、spaCy 未導入のためキーワード検索の信号が落ちている。抽出された記憶は英語で保存される。",
    "mem0試運転の進め方：今後、この部屋の作業は人間の読む作業記録.md と並行して、mem0 にも記憶していくことにした。",
]

m = build_memory()
for e in entries:
    r = m.add(e, user_id=USER_ID)
    n = len(r.get("results", []))
    print(f"added {n}: {e[:30]}...")
print("done")
