from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import rag  # 👈 This must come after sys.path fix inside /api/routes/rag.py

# Initialize FastAPI app
app = FastAPI(title="RAG API")

# ✅ Allow only local dev URLs (better than "*")
origins = [
    "http://127.0.0.1:8001",  # Swagger UI
    "http://localhost:8001",  # Alternate local access
]

# ✅ Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include the RAG router at /api/ prefix
app.include_router(rag.router, prefix="/api")

# ✅ Health check route
@app.get("/")
def root():
    return {"message": "RAG API is running"}
