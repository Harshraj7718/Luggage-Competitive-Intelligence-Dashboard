import pandas as pd


def compute_metrics():
    reviews = pd.read_csv("data/processed/reviews_sentiment.csv")
    products = pd.read_csv("data/processed/products_clean.csv")

    if reviews.empty or products.empty:
        print(" Missing data for metrics!")
        return

    brand_price = products.groupby("brand")["price"].mean().reset_index()
    brand_sentiment = reviews.groupby("brand")["sentiment"].mean().reset_index()

    df = pd.merge(brand_price, brand_sentiment, on="brand", how="inner")

    df.to_csv("data/processed/brand_metrics.csv", index=False)