from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from seslen_tts import Seslen, wav_yaz
import os
import uuid

app = FastAPI(title="Zaza Ses Motoru")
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

    if not istek.metin.strip():
        raise HTTPException(400, "Metin boş.")

    try:
        if motor is None:
            motor = Seslen()

        dosya = "/tmp/" + str(uuid.uuid4()) + ".wav"

        dalga = motor.tum(
            istek.metin,
            ses=istek.ses,
            uslup="masal"
        )

        wav_yaz(dosya, dalga)

        return {
            "durum": "başarılı",
            "ses_url": "/ses/" + os.path.basename(dosya)
        }

    except Exception as hata:
        raise HTTPException(500, str(hata))

@app.get("/ses/{dosya}")
def ses_dinle(dosya: str):
    guvenli_ad = os.path.basename(dosya)
    yol = "/tmp/" + guvenli_ad

    if not os.path.isfile(yol):
        raise HTTPException(404, "Ses dosyası bulunamadı.")

    return FileResponse(yol, media_type="audio/wav")
