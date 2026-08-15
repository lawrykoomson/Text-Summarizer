"""
Wraps the Sumy library's extractive summarizers behind a single,
simple interface. Sumy's tokenizer depends on NLTK's 'punkt' data
package, which needs a one-time download — _ensure_nltk_data() handles
that automatically on first run rather than requiring a manual setup
step.
"""

import nltk


def _ensure_nltk_data():
    for resource in ["punkt", "punkt_tab"]:
        try:
            nltk.data.find(f"tokenizers/{resource}")
        except LookupError:
            nltk.download(resource, quiet=True)


_ensure_nltk_data()

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.summarizers.lex_rank import LexRankSummarizer
from sumy.summarizers.luhn import LuhnSummarizer
from sumy.summarizers.text_rank import TextRankSummarizer
from sumy.summarizers.sum_basic import SumBasicSummarizer

ALGORITHMS = {
    "LexRank": LexRankSummarizer,
    "TextRank": TextRankSummarizer,
    "LSA": LsaSummarizer,
    "Luhn": LuhnSummarizer,
    "SumBasic": SumBasicSummarizer,
}


def summarize(text, algorithm="LexRank", sentence_count=3):
    """
    Extractive-summarize `text` down to `sentence_count` sentences
    using the chosen algorithm. Returns the summary as a single string
    (sentences in their original document order).
    """
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer_cls = ALGORITHMS.get(algorithm, LexRankSummarizer)
    summarizer = summarizer_cls()

    summary_sentences = summarizer(parser.document, sentence_count)
    return " ".join(str(s) for s in summary_sentences)


def compare_all(text, sentence_count=3):
    """Run every algorithm on the same text — useful for side-by-side
    comparison in the UI."""
    return {name: summarize(text, name, sentence_count) for name in ALGORITHMS}


def word_count(text):
    return len(text.split())