import os

CORPUS_DIR = "corpus"


def load_corpus(folder=CORPUS_DIR):
    """Read all .txt files. First line = title, rest = content."""
    documents = []
    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue
        with open(os.path.join(folder, filename), encoding="utf-8") as f:
            lines = f.read().strip().split("\n", 1)
        title = lines[0].strip()
        content = lines[1].strip() if len(lines) > 1 else ""
        documents.append({"filename": filename, "title": title, "content": content})
    return documents