import sys
sys.path.insert(0, ".")
from mem0_note import build_memory, USER_ID

entries = [
    "mem0試運転では、事実抽出用の LLM に Runcrate の GLM-5.3-Flash を採用しました。埋め込みについては、Runcrate API の埋め込みが有料だったため、ローカルの fastembed（多言語 MiniLM）を使うことに決めました。",
    "mem0試運転の計測では、記憶の追加に1件あたり約6秒、検索に0.4秒、初期化に2.7秒かかりました。検索スコアは低めで、spaCy を入れていないためキーワード検索の信号が落ちています。",
]
m = build_memory()
for e in entries:
    r = m.add(e, user_id=USER_ID)
    print("added", len(r.get("results", [])), ":", [x.get("memory") for x in r.get("results", [])])
