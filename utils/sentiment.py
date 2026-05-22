def analyze_sentiment(text):

    text_lower = text.lower()

    negative_words = [
        "angry",
        "bad",
        "worst",
        "hate",
        "terrible",
        "lawsuit",
        "suing",
        "fraud",
        "leak",
        "security",
        "not working",
        "broken",
        "issue",
        "problem",
        "complaint"
    ]

    positive_words = [
        "good",
        "great",
        "excellent",
        "thanks",
        "awesome",
        "perfect",
        "happy",
        "love"
    ]

    negative_score = sum(
        word in text_lower
        for word in negative_words
    )

    positive_score = sum(
        word in text_lower
        for word in positive_words
    )

    if negative_score > positive_score:

        return {
            "sentiment": "Negative",
            "score": 0.85
        }

    elif positive_score > negative_score:

        return {
            "sentiment": "Positive",
            "score": 0.90
        }

    return {
        "sentiment": "Neutral",
        "score": 0.60
    }