from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .producer import NotificationProducer

app = FastAPI(title="Serasa Transational API")
producer = NotificationProducer()

class NotificationSchema(BaseModel):
    user_id: str
    channel: str  # SMS, Email, Push
    content: str

@app.on_event("startup")
async def startup_event():
    await producer.start()

@app.post("/v1/send")
async def send_notification(payload: NotificationSchema):
    try:
        # Entrega a mensagem para o Kafka sem travar a API
        await producer.send_to_kafka("notifications", payload.model_dump())
        return {"status": "accepted", "id": payload.user_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erro interno na mensageria")

