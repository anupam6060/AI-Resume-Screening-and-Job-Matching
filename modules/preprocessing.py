
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize


def download_nltk_data():
    """Download the NLTK resources required for preprocessing."""
    resources = {
        "tokenizers/punkt": "punkt",
        "tokenizers/punkt_tab": "punkt_tab",
        "corpora/stopwords": "stopwords",
        "corpora/wordnet": "wordnet",
        "corpora/omw-1.4": "omw-1.4",
    }
    

    for path, package in resources.items():
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(package, quiet=True)


def preprocess_text(text):
    """Clean and preprocess resume or job description text."""

    if not isinstance(text, str) or not text.strip():
        return ""

    download_nltk_data()

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    tokens = word_tokenize(text)

    stop_words = set(stopwords.words("english"))
    lemmatizer = WordNetLemmatizer()

    cleaned_tokens = []

    for word in tokens:
        if word.isalnum() and word not in stop_words:
            cleaned_tokens.append(
                lemmatizer.lemmatize(word)
            )

    return " ".join(cleaned_tokens)
