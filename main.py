from scraper.amazon_scraper import scrape_products, scrape_reviews
from utils.helpers import preprocess_products
from analysis.sentiment import run_sentiment
from analysis.metrics import compute_metrics


if __name__ == "__main__":
    print("Scraping data...")
    scrape_products()
    scrape_reviews()

    print("Cleaning data...")
    preprocess_products()

    print("Running sentiment analysis...")
    run_sentiment()

    print("Computing metrics...")
    compute_metrics()

    print("Done! Run dashboard now.")