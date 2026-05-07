import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    return analyzer.polarity_scores(text)['compound']

def run_sentiment():
    df = pd.read_csv("data/raw/reviews.csv")

    if df.empty:
        print(" Reviews data is empty!")
        return

    df["sentiment"] = df["review"].apply(get_sentiment)

    df.to_csv("data/processed/reviews_sentiment.csv", index=False)