import os
import json
import hmac
import hashlib
from urllib.parse import parse_qsl

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import create_tables, add_user, use_spin, connect, set_spins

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

    try:
        return json.loads(data.get("user", "{}"))
    except json.JSONDecodeError:
        return None


@app.on_event("startup")
def startup():
    create_tables()


@app.get("/")
def home():
    return {"status": "Omad Shou server ishlayapti"}


@app.post("/api/me")
def get_me(body: InitData):
    user = verify_telegram_data(body.initData)

    if not user or not user.get("id"):
        raise HTTPException(status_code=401, detail="Tekshiruvdan o'tmadi")

    add_user(user["id"], user.get("username"))
    set_spins(user["id"], 20)

    db = connect()
    cursor = db.cursor()
    cursor.execute(
        "SELECT spins, points FROM users WHERE user_id = ?",
        (user["id"],)
    )
    result = cursor.fetchone()
    db.close()

    return {
        "user": user,
        "spins": result[0],
        "points": result[1]
    }


@app.post("/api/spin")
def spin(body: InitData):
    user = verify_telegram_data(body.initData)

    if not user or not user.get("id"):
        raise HTTPException(status_code=401, detail="Tekshiruvdan o'tmadi")

    add_user(user["id"], user.get("username"))

    if not use_spin(user["id"]):
        raise HTTPException(
            status_code=400,
            detail="Aylantirish imkoniyati qolmagan"
        )

    db = connect()
    cursor = db.cursor()
    cursor.execute(
        "SELECT spins FROM users WHERE user_id = ?",
        (user["id"],)
    )
    remaining = cursor.fetchone()[0]
    db.close()

    return {
        "success": True,
        "spins": remaining
    }
