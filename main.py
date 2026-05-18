from fastapi import FastAPI
from api import gpt_routes, milvus_routes

app = FastAPI(title="AI Service GPT + Milvus")

app.include_router(gpt_routes.router, prefix="/api")
app.include_router(milvus_routes.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "AI Service running"}
