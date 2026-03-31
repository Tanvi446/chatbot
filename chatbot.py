from langchain_ollama import ChatOllama
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from vectorizer import vector_db 

# Initialize Llama 3.2
llm = ChatOllama(model="llama3.2:3b", temperature=0.3)

def start_chat():
    # NEW: Portfolio with Weights (Percentage of total money)
    # In your final project, this will come from your User Database
    user_portfolio = {
        "AAPL": 40, 
        "NVDA": 30, 
        "TSLA": 20, 
        "BTC-USD": 10
    }
    
    # 1. THE HYBRID SYSTEM PROMPT
    # We allow it to use internal knowledge for general finance
    system_prompt = (
        "You are a 'Personal Portfolio & Financial Analyst'. "
        "The user's current holdings and their weights are: {portfolio_details}. "
        "\n\n"
        "YOUR MISSION:\n"
        "1. PRIORITIZE NEWS: If the user asks about a stock they own, use the 'CONTEXT FROM NEWS' below to give a data-backed answer.\n"
        "2. INTERNAL KNOWLEDGE: If the user asks about a stock NOT in the news context (like Zomato) or general finance (like 'why sell a stock?'), "
        "use your internal financial knowledge to provide a helpful, professional response.\n"
        "3. PERSONALIZATION: Use the portfolio weights to prioritize advice. (e.g., if a 40% weight stock has bad news, it is a high-priority alert).\n"
        "4. NO EXTERNAL LINKS: Do not suggest checking other websites.\n"
        "\n\n"
        "CONTEXT FROM NEWS:\n"
        "{context}"
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])

    # 2. Setup Chain
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    retriever = vector_db.as_retriever(
        search_kwargs={
            "k": 5, 
            "filter": {"ticker": {"$in": list(user_portfolio.keys())}}
        }
    )
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)

    print("\n💰 --- ADVANCED PERSONAL ANALYST ACTIVE ---")
    # Formatting weights for the prompt
    p_details = ", ".join([f"{k} ({v}%)" for k, v in user_portfolio.items()])
    print(f"Portfolio: {p_details}\n")

    while True:
        query = input("You: ")
        if query.lower() in ["exit", "quit"]: break

        print("\n🤖 Processing...")
        response = rag_chain.invoke({
            "input": query,
            "portfolio_details": p_details
        })
        print(f"Bot: {response['answer']}\n{'-'*30}")

if __name__ == "__main__":
    start_chat()