from fastapi import APIRouter
from pydantic import BaseModel
from services.gpt_service import generate_text

router = APIRouter()

class GPTRequest(BaseModel):
    prompt: str

@router.post("/gpt")
def gpt_endpoint(request: GPTRequest):
    response = generate_text(request.prompt)
    return {"response": response}
