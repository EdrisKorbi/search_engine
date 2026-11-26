from engine import BooleanEngine, TfidfEngine, load_corpus

docs = load_corpus()

tfidf = TfidfEngine(docs)
print("TF-IDF:")
for doc, score in tfidf.search("deep learning neural networks")[:5]:
    print(f"  {score:.3f}  {doc['title']}")

boolean = BooleanEngine(docs)
for op in ("AND", "OR"):
    results = boolean.search("learning neural", op)
    print(f"Boolean {op}: {[d['title'] for d in results]}")