# AI-Based E-commerce Compliance Document Summarizer

## Objective

To build an AI system that summarizes e-commerce compliance documents (privacy policy, refund policy, terms & conditions) and highlights key compliance insights.

## Tech Stack

* Python
* Flask (Web App)
* NLTK (Sentence tokenization)
* Sumy – LSA (Extractive summarization)

## How It Works

1. **Input**: User pastes text or uploads a `.txt` document
2. **Filtering**: Extracts compliance-related sentences using domain keywords
3. **Summarization (AI)**: Uses LSA (Sumy) to generate a concise summary
4. **Structuring**: Categorizes output into Privacy, Refund/Return, Payment, Shipping, Legal
5. **Metrics**: Shows compression %, keywords, and a compliance score

## Features

* Domain-specific (e-commerce compliance)
* File upload + text input
* Structured summaries (policy-wise)
* Keyword highlighting and scoring
* Simple, clean UI

## Run

```bash
pip install -r requirements.txt
python app.py
# open http://127.0.0.1:5000/
```
