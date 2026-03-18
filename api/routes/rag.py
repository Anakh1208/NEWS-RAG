from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sys, os

# Add root path to import custom modules
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, "../../"))
sys.path.insert(0, project_root)

# ✅ Import from rag_pipeline
from rag_pipeline import get_relevant_chunks, generate_answer

router = APIRouter()

# ✅ Define expected input format
class QueryRequest(BaseModel):
    query: str

@router.post("/query")
def query_rag(request: QueryRequest):
    try:
        # ✅ ONLY send the question string
        chunks = get_relevant_chunks(request.query)
        answer = generate_answer(request.query, chunks)

        return {
            "question": request.query,
            "context": [c["metadata"]["text"] for c in chunks],
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
