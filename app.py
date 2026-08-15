import streamlit as st
from summarizer import summarize, compare_all, word_count, ALGORITHMS
from sample_articles import SAMPLE_ARTICLES

st.set_page_config(page_title="Text Summarizer", page_icon="📝", layout="wide")

st.title("📝 Automatic Text Summarization System")
st.caption("End-of-Semester Project — Python, NLTK, Sumy")
st.write(
    "Paste a long article or document and get an automatic extractive "
    "summary — the system selects the most important sentences from the "
    "original text rather than generating new ones."
)

if "article_text" not in st.session_state:
    st.session_state.article_text = ""

st.subheader("🚀 No article handy? Try a sample")
cols = st.columns(len(SAMPLE_ARTICLES))
for col, (name, text) in zip(cols, SAMPLE_ARTICLES.items()):
    with col:
        if st.button(name, use_container_width=True):
            st.session_state.article_text = text

st.divider()

text = st.text_area(
    "Paste your text here",
    value=st.session_state.article_text,
    height=250,
    placeholder="Paste a long article, essay, or document...",
)

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    algorithm = st.selectbox("Summarization algorithm", list(ALGORITHMS.keys()))
with col2:
    sentence_count = st.slider("Summary length (sentences)", 1, 8, 3)
with col3:
    compare_mode = st.checkbox("Compare all algorithms")

if st.button("📝 Summarize", type="primary") and text.strip():
    original_words = word_count(text)

    if compare_mode:
        st.subheader("📊 Comparison across algorithms")
        with st.spinner("Running all summarizers..."):
            results = compare_all(text, sentence_count)

        for algo_name, summary in results.items():
            with st.expander(f"**{algo_name}**", expanded=True):
                st.write(summary)
                st.caption(
                    f"{word_count(summary)} words "
                    f"({word_count(summary) / original_words:.0%} of original)"
                )
    else:
        with st.spinner(f"Summarizing with {algorithm}..."):
            summary = summarize(text, algorithm, sentence_count)

        st.subheader(f"📋 Summary ({algorithm})")
        st.success(summary)

        summary_words = word_count(summary)
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Original length", f"{original_words} words")
        col_b.metric("Summary length", f"{summary_words} words")
        col_c.metric("Compression", f"{summary_words / original_words:.0%}")