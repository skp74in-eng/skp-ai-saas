from fastapi import APIRouter

router = APIRouter()

messages = []

@router.post("/send")
def send(msg: str):
    messages.append(msg)
    return {"status": "sent", "msg": msg}

@router.get("/all")
def all_messages():
    return {"messages": messages}