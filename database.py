import sqlite3

DB_NAME = "news_storage.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # Create a table for news. 'link' is UNIQUE so we don't save duplicates.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker TEXT,
            title TEXT,
            link TEXT UNIQUE,
            pub_date TEXT,
            content TEXT,
            sentiment TEXT DEFAULT 'Neutral'
        )
    ''')
    conn.commit()
    conn.close()

def save_to_sql(news_list):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    new_items = []

    for item in news_list:
        try:
            cursor.execute('''
                INSERT INTO news (ticker, title, link, pub_date, content)
                VALUES (?, ?, ?, ?, ?)
            ''', (item['ticker'], item['title'], item['link'], item['pub_date'], item['content']))
            # If the insert works, it's a "Fresh" item we've never seen before
            new_items.append(item)
        except sqlite3.IntegrityError:
            # This happens if the 'link' already exists. We just skip it.
            continue
            
    conn.commit()
    conn.close()
    return new_items # Returns ONLY the truly new items for the Vectorizer