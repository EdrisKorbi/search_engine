<p align="center">
  <img src="assets/banner.svg" alt="AI Document Search" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/streamlit-app-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/NLTK-preprocessing-green" alt="NLTK">
</p>

A small document search engine built for the **Techniques d'indexation et référencement** module (ISITCOM, 3rd year Licence, 2026-2027). It indexes a corpus of 12 articles about artificial intelligence and retrieves relevant documents through a web interface.

## Features

- **TF-IDF + cosine similarity**: results ranked by relevance, with a similarity score
- **Boolean search** (AND / OR) on an inverted index
- **Text preprocessing**: lowercase, cleaning, tokenization, stop-word removal, Porter stemming
- **Streamlit interface**: search bar, mode selector, result cards with title and excerpt
- Light and dark theme support, SVG icons

## How it works

<p align="center">
  <img src="assets/pipeline.svg" alt="Search pipeline" width="100%">
</p>

1. Documents and queries go through the **same** preprocessing pipeline.
2. Documents are indexed as TF-IDF vectors and as an inverted index.
3. The query is compared to every document, then results are sorted by descending score.

## Screenshots

| TF-IDF ranking | Boolean AND |
|---|---|
| ![TF-IDF](screenshots/02_tfidf_deep_learning_neural_networks.png) | ![AND](screenshots/05_boolean_and_learning_neural.png) |

## Getting started

```bash
git clone https://github.com/EdrisKorbi/search_engine.git
cd search_engine

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. NLTK data (tokenizer, stop words) is downloaded automatically on first run.

To rebuild the corpus from Wikipedia: `python fetch_corpus.py`.
To test the engine in the console: `python main.py`.

## Example queries

| Mode | Query | Expected |
|---|---|---|
| TF-IDF | `deep learning neural networks` | *Deep learning* ranked first (0.621) |
| TF-IDF | `self-driving cars` | *Self-driving car* (stemming: cars = car) |
| Boolean AND | `learning neural` | 4 documents |
| Boolean OR | `learning neural` | 9 documents |

## Project structure

```
search_engine/
├── assets/            # style.css, banner.svg, pipeline.svg
├── corpus/            # 12 .txt documents (title on first line)
├── engine/
│   ├── preprocessing.py   # preprocess()
│   ├── corpus.py          # load_corpus()
│   ├── tfidf.py           # TfidfEngine
│   └── boolean.py         # BooleanEngine
├── screenshots/
├── app.py             # Streamlit interface
├── icons.py           # inline SVG icons
├── main.py            # console test
├── fetch_corpus.py    # downloads the corpus from Wikipedia
└── requirements.txt
```

## Limitations

- Small English-only corpus
- No synonym or semantic understanding
- Boolean mode supports global AND / OR only (no NOT, no parentheses)

## Sources

Corpus text comes from English Wikipedia (CC BY-SA 4.0). The article list is in [`SOURCES.txt`](SOURCES.txt).

## Author

**Edris Korbi**, ISITCOM, 2026-2027