# 🧳 Luggage Competitive Intelligence Dashboard

## 📌 Project Overview

This project builds an **end-to-end competitive intelligence dashboard** for luggage brands on Amazon India.
It converts **raw product listings and customer reviews** into **actionable business insights** using data scraping, sentiment analysis, and interactive visualization.

---

## 🎯 Objective

The dashboard is designed to answer key business questions:

* Which brands are positioned as **premium vs budget**?
* Which brands rely heavily on **discounting strategies**?
* What are the **most common customer complaints and praises**?
* Which brands offer the **best value for money**?

---

## 🔄 End-to-End Workflow

```
Scraping → Data Cleaning → Sentiment Analysis → Metrics Computation → Dashboard Visualization
```

---

## 🏗️ System Architecture

```
            ┌───────────────┐
            │   Scraper     │
            │ (Playwright)  │
            └──────┬────────┘
                   │
                   ▼
            ┌───────────────┐
            │ Raw Dataset   │
            │ (Products +   │
            │ Reviews)      │
            └──────┬────────┘
                   │
                   ▼
            ┌───────────────┐
            │ Data Cleaning │
            │ (Pandas)      │
            └──────┬────────┘
                   │
                   ▼
            ┌───────────────┐
            │ Sentiment     │
            │ Analysis      │
            │ (TextBlob)    │
            └──────┬────────┘
                   │
                   ▼
            ┌───────────────┐
            │ Metrics &     │
            │ Aggregation   │
            └──────┬────────┘
                   │
                   ▼
            ┌───────────────┐
            │ Dashboard     │
            │ (Streamlit +  │
            │ Plotly)       │
            └───────────────┘
```

---

## 📂 Project Structure

```
luggage-dashboard/
│
├── data/
│   ├── raw/                # Raw scraped data
│   ├── processed/          # Cleaned and transformed data
│
├── scraper/                # Amazon scraping logic
├── analysis/               # Sentiment + theme extraction + metrics
├── dashboard/              # Streamlit dashboard
├── utils/                  # Helper functions
│
├── main.py                 # Pipeline entry point
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

* **Python**
* **Playwright** → Web scraping
* **Pandas / NumPy** → Data processing
* **TextBlob** → Sentiment analysis
* **Scikit-learn** → Theme extraction
* **Streamlit** → Interactive dashboard
* **Plotly** → Data visualization

---

## 🚀 Setup Instructions

### 1. Clone Repository

```
git clone <your-repo-link>
cd luggage-dashboard
```

---

### 2. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
python -m playwright install
python -m textblob.download_corpora
```

---

## ▶️ How to Run

### Step 1: Run Data Pipeline

```
python main.py
```

This will:

* Scrape product and review data
* Clean the dataset
* Perform sentiment analysis
* Generate brand-level metrics

---

### Step 2: Run Dashboard

```
streamlit run dashboard/app.py
```

---

## 📊 Dashboard Features

### 🔹 1. Overview

* Total brands, products, and reviews
* Average sentiment score
* Pricing distribution

---

### 🔹 2. Brand Comparison

* Average price by brand
* Sentiment comparison
* Ratings and review count

---

### 🔹 3. Interactive Filtering

* Brand selection
* Dynamic charts and tables

---

### 🔹 4. Insights Section

* Top-performing brand
* Customer satisfaction trends

---

## 🧠 Key Metrics

* **Average Price (₹)**
* **Sentiment Score (-1 to +1)**
* **Customer Rating**
* **Value Score = Sentiment / Price**

---

## 💡 Sample Insights

* Premium brands generally have higher sentiment but also higher prices
* Budget brands often rely on discounts to remain competitive
* Recurring complaints highlight issues such as **wheels, zippers, and durability**
* Some brands offer better value due to balanced price and sentiment

---

## ⚠️ Limitations

* Amazon scraping may fail due to anti-bot protection
* Dataset may be limited (sample-based in some cases)
* Sentiment analysis uses basic NLP (TextBlob)

---

## 🔮 Future Improvements

* LLM-based sentiment analysis for deeper insights
* Aspect-level sentiment (wheels, handle, material, etc.)
* Real-time scraping with proxy rotation
* Advanced UI with drilldowns and filters
* Fake review detection system
* Auto-generated AI insights (Agent Insights)


---

## 🏁 Conclusion

This project demonstrates:

* End-to-end data pipeline development
* NLP-based review analysis
* Interactive dashboard design
* Strong product thinking for decision-making tools

---

## 👤 Author

**Harsh**
(https://github.com/Harshraj7718/ 
https://www.linkedin.com/in/harsh-raj-4b803125a/)

---
