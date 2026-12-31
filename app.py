from fastapi import FastAPI
from pydantic import BaseModel
from seslen_tts import Seslen, wav_yaz
import os
import uuid

app = FastAPI()
motor = None

class Istek(BaseModel):
    metin: str
    ses: str = "nehir"

@app.get("/")
def ana():
    return {"durum": "Zaza ses sunucusu çalışıyor"}

@app.post("/seslendir")
def seslendir(istek: Istek):
    global motor

    if motor is None:
        motor = Seslen()

    dosya = "/tmp/" + str(uuid.uuid4()) + ".wav"

    wav_yaz(
        dosya,
        motor.tum(istek.metin, ses=istek.ses, uslup="masal")
    )

    return {
        "durum": "başarılı",
        "ses_url": "/ses/" + os.path.basename(dosya)
    }
