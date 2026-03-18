from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from transformers import pipeline

# 🔐 Initialize Pinecone client and index
pc = Pinecone(api_key="pcsk_2Sfybn_MvcGbtRbroHAuJr8K8QJBKxa1xHwH7ufLN6CFhRxn3fJ5vVixQKtx1gaKgC58do")
index = pc.Index("hindu-index")

# 🤖 Load embedding model and text generator
embedder = SentenceTransformer("all-MiniLM-L6-v2")
generator = pipeline("text2text-generation", model="google/flan-t5-base")

def get_relevant_chunks(query, top_k=5):
    query_vector = embedder.encode(query).tolist()
    response = index.query(vector=query_vector, top_k=top_k, include_metadata=True)
    return response.get("matches", [])

def build_context(matches):
    return "\n\n".join([m["metadata"].get("text", "") for m in matches if "metadata" in m])

def generate_answer(query, matches):
    context = build_context(matches)

    if not context.strip():
        return "No relevant information found in the documents."

    prompt = (
        "You are an AI assistant. Use the following context to answer the question.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n"
        "Answer:"
    )

    result = generator(prompt, max_length=400, do_sample=False)[0]["generated_text"]
    answer = result.split("Answer:")[-1].strip()
    return answer
if __name__ == "__main__":
    query = input("🔍 Enter your query: ")
    matches = get_relevant_chunks(query)
    answer = generate_answer(query, matches)
    print(f"\n🎯 Answer:\n{answer}")
