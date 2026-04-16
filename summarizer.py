from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

def summarize_text(text, sentences_count=2):
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LsaSummarizer()

    summary = summarizer(parser.document, sentences_count)
    summary_text = " ".join([str(sentence) for sentence in summary])

    # Stats
    original_words = len(text.split())
    summary_words = len(summary_text.split())
    compression = round((1 - summary_words / original_words) * 100, 2) if original_words > 0 else 0

    # Keywords
    keywords = ["privacy", "payment", "compliance", "data", "security", "gdpr"]
    found_keywords = [k for k in keywords if k in text.lower()]

    # Compliance Score
    score = min(len(found_keywords) * 20, 100)

    # Highlight keywords in summary
    for word in found_keywords:
        summary_text = summary_text.replace(word, f"<b>{word}</b>")

    return {
        "summary": summary_text,
        "original_words": original_words,
        "summary_words": summary_words,
        "compression": compression,
        "keywords": found_keywords,
        "score": min(len(found_keywords) * 20, 100)
    }