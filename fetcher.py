import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime

HOURS_WINDOW = 0.4 

def fetch_rss_news(ticker_list):
    now = datetime.now(timezone.utc)
    headers = {"User-Agent": "Mozilla/5.0"}
    all_news = []

    for ticker in ticker_list:
        url = f"https://finance.yahoo.com/rss/headline?s={ticker}"
        try:
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.content, features="xml")
            items = soup.find_all("item")

            for item in items:
                pub_date_str = item.pubDate.text
                pub_date = parsedate_to_datetime(pub_date_str)
                
                if (now - pub_date) <= timedelta(hours=HOURS_WINDOW):
                    # We store everything in a dictionary (cleaner for backend)
                    all_news.append({
                        "ticker": ticker,
                        "title": item.title.text,
                        "link": item.link.text,
                        "pub_date": pub_date_str,
                        # We use 'description' as content if available
                        "content": item.description.text if item.description else item.title.text
                    })
        except Exception as e:
            print(f"Error fetching {ticker}: {e}")
            
    return all_news