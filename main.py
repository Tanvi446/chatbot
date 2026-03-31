import schedule
import time
from fetcher import fetch_rss_news
from database import init_db, save_to_sql
from vectorizer import store_in_vector_db

# The same Hot/Medium/Cold lists from your code
HOT = ['AAPL', 'SSNLF', 'BTC-USD']
MEDIUM = ['NVDA', 'TSLA']
COLD = ['HOOD', 'MSFT', 'COIN', 'AMZN', 'META', 'INFY.NS', 'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS']

def run_pipeline(tickers, label):
    print(f"--- Running {label} Pipeline ---")
    
    # 1. Fetch from Yahoo
    raw_news = fetch_rss_news(tickers)
    
    # 2. Save to SQL (returns only the new ones)
    fresh_news = save_to_sql(raw_news)
    
    # 3. Save to Vector DB for the Chatbot
    store_in_vector_db(fresh_news)
    
    print(f"Finished {label}. Found {len(raw_news)} total, {len(fresh_news)} were new.")

# --- INITIALIZE ---
init_db()

# --- SCHEDULE ---
schedule.every(1).minutes.do(lambda: run_pipeline(HOT, "HOT"))
schedule.every(2).minutes.do(lambda: run_pipeline(MEDIUM, "MEDIUM"))
schedule.every(5).minutes.do(lambda: run_pipeline(COLD, "COLD"))

print("🚀 Financial Backend System Started...")
while True:
    schedule.run_pending()
    time.sleep(1)