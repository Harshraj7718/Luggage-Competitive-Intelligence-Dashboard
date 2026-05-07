import pandas as pd

def scrape_products():
    data = [
        {"brand": "Safari", "title": "Safari Luggage", "price": 3000, "rating": 4.2},
        {"brand": "VIP", "title": "VIP Suitcase", "price": 4500, "rating": 4.5},
        {"brand": "Skybags", "title": "Skybags Trolley", "price": 3500, "rating": 4.1},
        {"brand": "AmericanTourister", "title": "AT Luggage", "price": 5000, "rating": 4.6},
    ]

    df = pd.DataFrame(data)
    df.to_csv("data/raw/products.csv", index=False)


def scrape_reviews():
    data = [
        {"brand": "Safari", "review": "Very durable and strong", "rating": 5},
        {"brand": "Safari", "review": "Wheels broke quickly", "rating": 2},
        {"brand": "VIP", "review": "Premium quality", "rating": 5},
        {"brand": "VIP", "review": "Too expensive", "rating": 3},
        {"brand": "Skybags", "review": "Good value for money", "rating": 4},
        {"brand": "Skybags", "review": "Zipper issue", "rating": 2},
    ]

    df = pd.DataFrame(data)
    df.to_csv("data/raw/reviews.csv", index=False)