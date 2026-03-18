import json
from tqdm import tqdm
from sentence_transformers import SentenceTransformer

# Load a lightweight local embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    return model.encode(text, convert_to_numpy=True).tolist()

def main():
    # Load crawled pages
    with open("crawled_pages.json", "r", encoding="utf-8") as f:
        pages = json.load(f)

    out = []

    for page in tqdm(pages, desc="📌 Embedding pages"):
        content = page.get("content", "").strip()



        # Only embed if content is long enough
        if len(content) < 500:
            continue  # Skip short/invalid pages

        emb = get_embedding(content[:1000])  # Use only first 1000 chars
        out.append({
            "url": page.get("url", ""),
            "parent_url": page.get("parent_url", ""),
            "content": content,
            "embedding": emb
        })

    # Save output as vectorized_data.json
    with open("vectorized_data.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print(f"✅ Done: Saved {len(out)} vectorized entries to vectorized_data.json")

if __name__ == "__main__":
    main()
