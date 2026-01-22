from fastapi import APIRouter, HTTPException
from app.models import ChatQuery
from app.rag.qa import ask_question

router = APIRouter()

@router.post("/chat/{user_id}")
def chat(user_id: str, q: ChatQuery):
    try:
        answer = ask_question(user_id, q.query)
        return {"answer": answer}
    except FileNotFoundError:
        raise HTTPException(
            status_code=404, 
            detail="No document found. Please upload a document first."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing your question: {str(e)}"
        )
