from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
import numpy as np

# ✅ Load SentenceTransformer model (can switch if needed)
model = SentenceTransformer('all-MiniLM-L6-v2')

# ✅ Initialize Pinecone client
pc = Pinecone(api_key="pcsk_2Sfybn_MvcGbtRbroHAuJr8K8QJBKxa1xHwH7ufLN6CFhRxn3fJ5vVixQKtx1gaKgC58do")  # 🔁 Replace with actual API key
index = pc.Index("hindu-index")             # 🔁 Replace with your Pinecone index name

def get_query_embedding(query_text):
    return model.encode(query_text, convert_to_numpy=True).tolist()

def retrieve(query_text, top_k=5):
    query_vector = get_query_embedding(query_text)
    
    try:
        response = index.query(
            vector=query_vector,
            top_k=top_k,
            include_metadata=True
        )
        return response.get('matches', [])
    
    except Exception as e:
        print("❌ Error during Pinecone query:", e)
        return []

if __name__ == "__main__":
    query = input("🔍 Enter your query: ")
    results = retrieve(query)

    if not results:
        print("⚠️ No matching results found.")
    else:
        print(f"\n🔎 Top {len(results)} result(s):\n")
        for i, match in enumerate(results):
            metadata = match.get('metadata', {})
            print(f"{i+1}. 📌 URL: {metadata.get('url', 'N/A')}")
            print(f"    🔗 Parent URL: {metadata.get('parent_url', 'N/A')}")
            print(f"    📄 Snippet: {metadata.get('text', '')[:300]}...\n")
