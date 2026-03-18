from pinecone import Pinecone
import json
import uuid
from tqdm import tqdm

# ✅ Initialize Pinecone client (v3.x)
pc = Pinecone(api_key="pcsk_5iD6Js_98fY7EKj75HaRGabV8zvRtsDfop8HN7eBRRxAR1C8BA63LcjG286XSAdn2Lu26i")
index = pc.Index("learnkonnect-index")  # Replace with your actual Pinecone index name

def upload():
    with open("vectorized_data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    batch = []
    for item in tqdm(data, desc="Uploading vectors"):
        vector = {
            "id": str(uuid.uuid4()),
            "values": item["embedding"],
            "metadata": {
                "url": item.get("url", ""),
                "parent_url": item.get("parent_url", ""),  # ✅ safe fallback
                "text": item.get("content", "")[:1000]     # ✅ safe fallback
            }
        }
        batch.append(vector)

        # Upload in batches of 100
        if len(batch) == 100:
            index.upsert(vectors=batch)
            batch = []

    if batch:
        index.upsert(vectors=batch)

    print("✅ Upload complete.")

if __name__ == "__main__":
    upload()
