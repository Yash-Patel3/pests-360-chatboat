from fastapi import APIRouter
from pydantic import BaseModel

from app.services.chat_service import get_qa_chain

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.get("/")
def home():
    return {"message": "RAG chatbot API is running"}
@router.post("/chat")
def chat(request: ChatRequest):

    qa_chain = get_qa_chain()

    result = qa_chain.invoke({
        "query": request.question
    })

    return {
        "question": request.question,
        "answer": result["result"],
        "sources": [
            doc.metadata for doc in result["source_documents"]
        ]
    }