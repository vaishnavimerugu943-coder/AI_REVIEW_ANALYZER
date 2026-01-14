from textblob import TextBlob
import re

def analyze_review(review):
    analysis = TextBlob(review)
    polarity = analysis.sentiment.polarity

    # Base sentiment logic
    if polarity > 0:
        sentiment = "Positive"
        trust_score = int(polarity * 100)
        status = "Genuine Review"
    elif polarity < 0:
        sentiment = "Negative"
        trust_score = int(abs(polarity) * 100)
        status = "Suspicious Review"
    else:
        sentiment = "Neutral"
        trust_score = 50
        status = "Uncertain Review"

    # -------------------------------
    # Fake Review Detection Rules
    # -------------------------------
    words = review.lower().split()

    # Rule 1: Very short review
    if len(words) < 4:
        trust_score -= 20
        status = "Suspicious Review"

    # Rule 2: Repeated words
    if len(words) != len(set(words)):
        trust_score -= 15
        status = "Suspicious Review"

    # Rule 3: Too many exclamations
    if review.count("!") > 3:
        trust_score -= 15
        status = "Suspicious Review"

    # Rule 4: Promotional keywords
    promo_words = ["buy now", "best ever", "guaranteed", "100%"]
    for p in promo_words:
        if p in review.lower():
            trust_score -= 20
            status = "Suspicious Review"

    # Keep score between 0–100
    trust_score = max(0, min(100, trust_score))

    return {
        "sentiment": sentiment,
        "trust_score": trust_score,
        "status": status
    }