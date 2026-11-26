import html
from pathlib import Path

import streamlit as st

import icons
from engine import BooleanEngine, TfidfEngine, load_corpus

st.set_page_config(page_title="AI Search Engine", page_icon=":material/search:")

st.markdown(
    f"<style>{Path('assets/style.css').read_text(encoding='utf-8')}</style>",
    unsafe_allow_html=True,
)


@st.cache_resource
def get_engines():
    docs = load_corpus()
    return TfidfEngine(docs), BooleanEngine(docs), len(docs)


def excerpt(text, length=220):
    text = text.replace("\n", " ")
    return text[:length].rstrip() + ("..." if len(text) > length else "")


def card(doc, score=None):
    """Return one result card as a single-line HTML string."""
    title = html.escape(doc["title"])
    text = html.escape(excerpt(doc["content"]))
    score_html = ""
    if score is not None:
        score_html = (
            f'<div class="score">{icons.TARGET}<span>Similarity {score:.3f}</span>'
            f'<div class="score-bar"><div class="score-fill" style="width:{score * 100:.0f}%"></div></div></div>'
        )
    return (
        f'<div class="card"><div class="card-title">{icons.FILE}{title}</div>'
        f'<div class="card-text">{text}</div>{score_html}</div>'
    )


tfidf, boolean, n_docs = get_engines()

# ---- Home ----
st.markdown(
    f'<div class="hero"><div class="hero-icon">{icons.SEARCH}</div><h1>AI Document Search</h1></div>'
    '<div class="subtitle">Find relevant documents with TF-IDF ranking or Boolean search.</div>'
    f'<span class="chip">{icons.DATABASE}{n_docs} documents indexed</span>',
    unsafe_allow_html=True,
)
st.write("")

# ---- Search form (Enter key submits) ----
with st.form("search"):
    query = st.text_input(
        "Query", placeholder="e.g. deep learning neural networks", label_visibility="collapsed"
    )
    col1, col2 = st.columns([3, 1])
    mode = col1.radio(
        "Search mode",
        ["TF-IDF (ranked)", "Boolean AND", "Boolean OR"],
        horizontal=True,
    )
    col2.form_submit_button("Search", icon=":material/search:", use_container_width=True)

# ---- Results ----
if query.strip():
    if mode.startswith("TF-IDF"):
        results = tfidf.search(query)
        cards = [card(doc, score) for doc, score in results]
    else:
        operator = "AND" if mode.endswith("AND") else "OR"
        results = boolean.search(query, operator)
        cards = [card(doc) for doc in results]

    if results:
        st.markdown(f"**{len(results)} result(s)**")
        st.markdown("".join(cards), unsafe_allow_html=True)
    else:
        st.info("No document matches your query.", icon=":material/search_off:")