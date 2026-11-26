import streamlit as st

from engine import BooleanEngine, TfidfEngine, load_corpus

st.set_page_config(page_title="AI Search Engine", page_icon="🔎")


@st.cache_resource
def get_engines():
    """Build the indexes once and reuse them across reruns."""
    docs = load_corpus()
    return TfidfEngine(docs), BooleanEngine(docs), len(docs)


def excerpt(text, length=200):
    text = text.replace("\n", " ")
    return text[:length].rstrip() + ("..." if len(text) > length else "")


tfidf, boolean, n_docs = get_engines()

# ---- Home ----
st.title("🔎 AI Document Search Engine")
st.write(
    f"Search a collection of **{n_docs} documents** about Artificial Intelligence. "
    "Choose a search mode, type your keywords, and get the matching documents."
)

# ---- Search form ----
query = st.text_input("Your query", placeholder="e.g. deep learning neural networks")
mode = st.radio(
    "Search mode",
    ["TF-IDF (ranked)", "Boolean AND", "Boolean OR"],
    horizontal=True,
)

# ---- Results ----
if query.strip():
    if mode.startswith("TF-IDF"):
        results = tfidf.search(query)
        st.subheader(f"{len(results)} result(s)")
        for doc, score in results:
            st.markdown(f"### {doc['title']}")
            st.caption(f"Similarity score: {score:.3f}")
            st.write(excerpt(doc["content"]))
            st.divider()
    else:
        operator = "AND" if mode.endswith("AND") else "OR"
        results = boolean.search(query, operator)
        st.subheader(f"{len(results)} result(s)")
        for doc in results:
            st.markdown(f"### {doc['title']}")
            st.write(excerpt(doc["content"]))
            st.divider()
    if not results:
        st.info("No document matches your query.")