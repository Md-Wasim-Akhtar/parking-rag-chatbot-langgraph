from fastapi import APIRouter
from pydantic import BaseModel

from app.langgraph.workflow import graph

router = APIRouter()


class ChatRequest(BaseModel):

    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    message = request.message.lower()

    # =====================================
    # NORMAL CHATBOT QUESTIONS
    # =====================================

    if (
        "parking charges" in message
        or "working hours" in message
        or "location" in message
    ):

        return {
            "response":
                "Parking facility is available near Gate 2. "
                "Working hours are 8 AM to 10 PM. "
                "Parking charges are Rs.50/hour."
        }

    # =====================================
    # RESERVATION WORKFLOW
    # =====================================

    if "reserve" in message:

        initial_state = {

            "user_message": request.message,

            "reservation_data": {

                "name": "Md Wasim Akhtar",

                "vehicle": "JH 10 GN 2573",

                "date": "18th May 2026",

                "time": "9:00 AM"
            },

            "admin_decision": "",

            "file_status": ""
        }

        result = graph.invoke(initial_state)

        return {
            "response":
                "Reservation workflow completed successfully",
            "workflow_result": result
        }

    return {
        "response": "I can help with parking reservations."
    }