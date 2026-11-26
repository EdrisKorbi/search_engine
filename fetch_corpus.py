import json
import os
import urllib.parse
import urllib.request

ARTICLES = {
    "ai_introduction": "Artificial intelligence",
    "machine_learning": "Machine learning",
    "deep_learning": "Deep learning",
    "neural_networks": "Artificial neural network",
    "ai_healthcare": "Artificial intelligence in healthcare",
    "ai_education": "Artificial intelligence in education",
    "ai_finance": "Artificial intelligence in finance",
    "autonomous_vehicles": "Self-driving car",
    "natural_language_processing": "Natural language processing",
    "computer_vision": "Computer vision",
    "ai_ethics": "Ethics of artificial intelligence",
    "ai_future_jobs": "Workplace impact of artificial intelligence",
}

MAX_WORDS = 250
API = "https://en.wikipedia.org/w/api.php"


def fetch_extract(title):
    params = urllib.parse.urlencode({
        "action": "query",
        "prop": "extracts",
        "explaintext": 1,
        "redirects": 1,
        "titles": title,
        "format": "json",
    })
    req = urllib.request.Request(
        f"{API}?{params}",
        headers={"User-Agent": "SearchEngineMiniProject/1.0 (student project)"},
    )
    with urllib.request.urlopen(req) as resp:
        data = json.load(resp)
    page = next(iter(data["query"]["pages"].values()))
    return page.get("extract", "")


os.makedirs("corpus", exist_ok=True)
sources = []

for filename, title in ARTICLES.items():
    text = fetch_extract(title)
    # keep only the lead paragraphs (before the first "== Section ==")
    text = text.split("\n==")[0]
    words = text.split()[:MAX_WORDS]
    body = " ".join(words)
    with open(f"corpus/{filename}.txt", "w", encoding="utf-8") as f:
        f.write(f"{title}\n\n{body}\n")
    sources.append(f"{filename}.txt -> https://en.wikipedia.org/wiki/{title.replace(' ', '_')}")
    print(f"OK: {filename}.txt ({len(words)} words)")

with open("SOURCES.txt", "w", encoding="utf-8") as f:
    f.write("Source: Wikipedia (CC BY-SA 4.0)\n\n" + "\n".join(sources) + "\n")