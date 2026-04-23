from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from nltk.tokenize import sent_tokenize
import nltk

nltk.download('punkt')

# E-commerce compliance keywords
compliance_keywords = [
    "refund", "return", "replacement", "exchange",
    "privacy", "data", "gdpr", "cookies",
    "payment", "transaction", "billing",
    "shipping", "delivery", "shipment",
    "terms", "conditions", "policy",
    "security", "fraud", "cancel", "cancellation",
    "user data", "personal information"
]

def extract_compliance_sentences(text):
    sentences = sent_tokenize(text)
    filtered = []

    for sentence in sentences:
        if any(keyword in sentence.lower() for keyword in compliance_keywords):
            filtered.append(sentence)

    return " ".join(filtered)

def summarize_text(text, sentences_count=3):

    # Step 1: Filter compliance content
    filtered_text = extract_compliance_sentences(text)

    if not filtered_text.strip():
        filtered_text = text

    # Step 2: Summarization
    parser = PlaintextParser.from_string(filtered_text, Tokenizer("english"))
    summarizer = LsaSummarizer()

    total_sentences = len(list(parser.document.sentences))

    # 🔹 ADDED: dynamic summary size (25%)
    sentences_count = int(total_sentences * 0.25)

    # 🔹 ADDED: limits
    sentences_count = max(15, sentences_count)
    sentences_count = min(80, sentences_count)

    sent_count = min(sentences_count, max(1, total_sentences - 1))

    summary = summarizer(parser.document, sent_count)
    summary_text = " ".join(str(sentence) for sentence in summary)

    # Step 3: Categorization
    sections = {
        "Privacy": [],
        "Refund/Return": [],
        "Payment": [],
        "Shipping": [],
        "Legal": []
    }

    for sentence in summary_text.split("."):
        s = sentence.lower()
        if "privacy" in s or "data" in s:
            sections["Privacy"].append(sentence.strip())
        elif "refund" in s or "return" in s:
            sections["Refund/Return"].append(sentence.strip())
        elif "payment" in s or "billing" in s:
            sections["Payment"].append(sentence.strip())
        elif "shipping" in s or "delivery" in s:
            sections["Shipping"].append(sentence.strip())
        else:
            sections["Legal"].append(sentence.strip())

    structured_summary = ""
    for key, value in sections.items():
        if value:
            structured_summary += f"<b>{key}:</b> " + ". ".join(value) + ".<br><br>"

    # Stats
    original_words = len(text.split())
    summary_words = len(summary_text.split())
    compression = round((1 - summary_words / original_words) * 100, 2) if original_words > 0 else 0

    # Keywords
    found_keywords = [k for k in compliance_keywords if k in text.lower()]

    # Score
    score = min(len(found_keywords) * 5, 100)

    return {
        "summary": structured_summary,
        "original_words": original_words,
        "summary_words": summary_words,
        "compression": compression,
        "keywords": found_keywords,
        "score": score
    }