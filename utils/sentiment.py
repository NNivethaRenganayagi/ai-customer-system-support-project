from transformers import pipeline


# LOAD SENTIMENT MODEL
sentiment_pipeline = pipeline(
    "sentiment-analysis"
)


# ANALYZE SENTIMENT
def analyze_sentiment(text):

    result = sentiment_pipeline(text)[0]

    label = result["label"]

    score = result["score"]

    # NORMALIZE LABELS
    if label.upper() == "POSITIVE":

        sentiment = "Positive"

    elif label.upper() == "NEGATIVE":

        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "score": score
    }