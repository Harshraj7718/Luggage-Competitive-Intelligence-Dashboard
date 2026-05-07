import pandas as pd

def preprocess_products():
    df = pd.read_csv("data/raw/products.csv")

    if df.empty:
        print(" Products data is empty!")
        return

    df.to_csv("data/processed/products_clean.csv", index=False)