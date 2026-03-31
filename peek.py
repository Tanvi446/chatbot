from vectorizer import vector_db

# 1. Ask ChromaDB for the total count of news "chunks"
try:
    count = vector_db._collection.count()
    print(f"📊 Items in AI Memory: {count}")

    if count > 0:
        # 2. Grab the 3 most recent things added
        # We search for 'news' generally to see what comes up
        results = vector_db.similarity_search("latest news", k=3)
        
        print("\n--- 🔎 TOP 3 ITEMS IN MEMORY ---")
        for i, res in enumerate(results):
            print(f"\n[Result {i+1}]")
            print(f"Ticker: {res.metadata.get('ticker')}")
            print(f"Content: {res.page_content[:150]}...") # Show first 150 chars
            print(f"Link: {res.metadata.get('link')}")
    else:
        print("⚠️ AI Memory is currently empty. Let main.py run for a few more minutes!")

except Exception as e:
    print(f"❌ Error checking memory: {e}")