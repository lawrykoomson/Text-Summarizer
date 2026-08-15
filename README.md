# 📝 Automatic Text Summarization System

An interactive application that automatically generates extractive
summaries from long text documents — condensing an article down to its
most important sentences, selected algorithmically rather than rewritten.

Built solo as an end-of-semester individual project.

## Features

- **5 extractive summarization algorithms** — LexRank, TextRank, LSA,
  Luhn, and SumBasic (all via the Sumy library), selectable per run
- **Adjustable summary length** — choose how many sentences the summary
  should contain
- **Side-by-side algorithm comparison mode** — run all 5 algorithms on
  the same text at once and compare which sentences each one selects
- **Compression stats** — word count and compression ratio shown for
  every summary generated
- **Frictionless demo mode** — 3 original sample articles included for
  instant testing, no need to paste your own text first

## How It Works

This is **extractive** summarization, not generative — the system doesn't
write new sentences. It scores every sentence in the source text by
importance (using graph-based methods like LexRank/TextRank, or
matrix-decomposition methods like LSA, depending on the algorithm chosen)
and returns the top-scoring sentences in their original order.

```
Input text
      ↓
Sentence tokenization (NLTK, via Sumy)
      ↓
Sentence importance scoring (algorithm-specific — graph centrality,
matrix decomposition, or word-frequency based, depending on the method)
      ↓
Top N sentences selected and returned in original document order
```

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Summarization | Sumy (LexRank, TextRank, LSA, Luhn, SumBasic) |
| Tokenization | NLTK (via Sumy) |
| Language | Python 3 |

## Project Structure

```
text-summarizer/
├── app.py               # Streamlit UI — text input, algorithm selection, comparison mode
├── summarizer.py           # Sumy wrapper: unified interface across all 5 algorithms
├── sample_articles.py         # 3 original sample articles for frictionless demoing
└── requirements.txt              # Python dependencies
```

## Running Locally

```bash
git clone https://github.com/lawrykoomson/Text-Summarizer.git
cd Text-Summarizer
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

On first run, the app automatically downloads NLTK's `punkt` tokenizer
data (a few seconds, one-time, requires internet) — no manual setup step
needed.

## Design Notes

- **Why 5 algorithms instead of 1**: each extractive method makes
  different tradeoffs — LexRank and TextRank use graph-based sentence
  centrality (similar sentences "vote" for each other's importance), LSA
  uses matrix decomposition to find latent topics, Luhn uses word
  frequency with position weighting, and SumBasic uses straightforward
  word-probability scoring. Letting users compare them side by side is
  more informative than presenting one as definitively "correct."
- **Extractive, not abstractive**: this system selects existing
  sentences rather than generating new text (which would require a
  transformer-based model like BART or T5, a substantially heavier
  dependency). Extractive summarization is fast, doesn't hallucinate
  facts not in the source text, and is well suited to this project's
  scope.
- **Sample articles were written from scratch** for this project
  specifically, to avoid any copyright concerns with using real
  published articles as demo content.

## Author

**Lawrence Koomson**
Data Engineering & Cloud Computing student, University of Cape Coast
[LinkedIn](https://www.linkedin.com/in/lawrence-koomson-689774266/) · [GitHub](https://github.com/lawrykoomson)