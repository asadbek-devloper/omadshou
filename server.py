import os
import json
import hmac
import hashlib
from urllib.parse import parse_qsl

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://asadbek-devloper.github.io"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class InitData(BaseModel):
    initData: str

def verify_telegram_data(init_data):
    token = os.getenv("BOT_TOKEN")
    if not token:
        return None

    data = dict(parse_qsl(init_data))
    received_hash = data.pop("hash", None)

    if not received_hash:
        return None

    check_string = "\n".join(
        f"{key}={value}" for key, value in sorted(data.items())
    )

    secret = hmac.new(
        b"WebAppData", token.encode(), hashlib.sha256
    ).digest()

    calculated_hash = hmac.new(
        secret, check_string.encode(), hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(calculated_hash, received_hash):
        return None

    user = json.loads(data.get("user", "{}"))
    return user

@app.get("/")
def home():
    return {"status": "Omad Shou server ishlayapti"}

@app.post("/api/me")
def get_me(body: InitData):
    user = verify_telegram_data(body.initData)

    if not user:
        raise HTTPException(status_code=401, detail="Tekshiruvdan o'tmadi")

    return {"user": user}
