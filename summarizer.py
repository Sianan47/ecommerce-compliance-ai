from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

from transformers import pipeline
from nltk.tokenize import sent_tokenize
import nltk

nltk.download('punkt')

# 🔹 Load transformer model
transformer_model = pipeline("summarization", model="facebook/bart-large-cnn")

# Keywords
compliance_keywords = [
    "refund", "return", "replacement", "exchange",
    "privacy", "data", "gdpr", "cookies",
    "payment", "transaction", "billing",
    "shipping", "delivery", "shipment",
    "terms", "conditions", "policy",
    "security", "fraud", "cancel", "cancellation",
    "user data", "personal information"
]

# 🔹 Keyword scoring
def extract_compliance_sentences(text):
    sentences = sent_tokenize(text)
    scored = []

    for sentence in sentences:
        score = sum(1 for keyword in compliance_keywords if keyword in sentence.lower())
        if score > 0:
            scored.append((sentence, score))

    scored.sort(key=lambda x: x[1], reverse=True)

    top_n = int(len(sentences) * 0.6)
    selected = [s[0] for s in scored[:top_n]]

    return " ".join(selected)


def summarize_text(text):

    # Step 1: Extract relevant text
    filtered_text = extract_compliance_sentences(text)
    if len(filtered_text.split()) < 200:
        filtered_text = text

    # Step 2: SUMY
    parser = PlaintextParser.from_string(filtered_text, Tokenizer("english"))
    summarizer = LsaSummarizer()

    summarizer.stemmer = Stemmer("english")
    summarizer.stop_words = get_stop_words("english")

    total_sentences = len(list(parser.document.sentences))

    sent_count = int(total_sentences * 0.3)
    sent_count = max(10, min(sent_count, 50))

    sumy_summary = summarizer(parser.document, sent_count)
    sumy_text = " ".join(str(sentence) for sentence in sumy_summary)

    # Step 3: TRANSFORMER
    max_chunk = 1000
    chunks = []
    temp_text = sumy_text

    while len(temp_text) > max_chunk:
        split_index = temp_text.rfind('.', 0, max_chunk)
        if split_index == -1:
            split_index = max_chunk
        chunks.append(temp_text[:split_index])
        temp_text = temp_text[split_index:]

    chunks.append(temp_text)

    final_parts = []

    for chunk in chunks:
        result = transformer_model(
            chunk,
            max_length=150,
            min_length=50,
            do_sample=False
        )
        final_parts.append(result[0]['summary_text'])

    summary_text = " ".join(final_parts)

    # Step 4: Categorization
    sections = {
        "Privacy": [],
        "Refund/Return": [],
        "Payment": [],
        "Shipping": [],
        "Legal": []
    }

    for sentence in sent_tokenize(summary_text):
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
    compression = round((1 - summary_words / original_words) * 100, 2)

    # Keywords
    found_keywords = [k for k in compliance_keywords if k in text.lower()]
    score = min(len(found_keywords) * 5, 100)

    # ✅ NEW: Compliance Coverage
    coverage = {
        "Privacy": any(k in found_keywords for k in ["privacy", "data", "gdpr"]),
        "Refund": any(k in found_keywords for k in ["refund", "return"]),
        "Payment": any(k in found_keywords for k in ["payment", "billing"]),
        "Shipping": any(k in found_keywords for k in ["shipping", "delivery"]),
        "Legal": any(k in found_keywords for k in ["terms", "conditions", "policy"])
    }

    return {
        "summary": structured_summary,
        "original_words": original_words,
        "summary_words": summary_words,
        "compression": compression,
        "keywords": found_keywords,
        "score": score,
        "coverage": coverage  # ✅ NEW
    }