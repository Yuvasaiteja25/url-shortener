from fastapi import FastAPI, HTTPException, Header
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.shortener import generate_short_code
from app.database import init_db, save_url, get_url, increment_clicks, get_stats, delete_url, get_user_urls
from mangum import Mangum
import base64
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

class ShortenRequest(BaseModel):
    long_url: str

def get_user_id(authorization: str = None):
    if not authorization:
        return None
    try:
        token = authorization.split(" ")[-1] if " " in authorization else authorization
        payload = token.split(".")[1]
        padding = 4 - len(payload) % 4
        payload += "=" * padding
        decoded = json.loads(base64.b64decode(payload))
        return decoded.get("sub")
    except:
        return None

@app.get("/")
def home():
    return {"message": "Hello Teja"}

@app.post("/shorten")
def shorten_url(request: ShortenRequest, authorization: str = Header(None)):
    user_id = get_user_id(authorization)
    code = generate_short_code(request.long_url , user_id)
    save_url(code, request.long_url, user_id)
    return {
        "short_code": code,
        "short_url": f"https://irk8ymib9j.execute-api.ap-south-1.amazonaws.com/{code}"
    }

@app.get("/my-urls")
def my_urls(authorization: str = Header(None)):
    user_id = get_user_id(authorization)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not logged in")
    urls = get_user_urls(user_id)
    return {"urls": urls}

@app.get("/stats/{code}")
def url_stats(code: str):
    stats = get_stats(code)
    if not stats:
        raise HTTPException(status_code=404, detail="Short code not found")
    return stats

@app.get("/{code}")
def redirect_url(code: str):
    long_url = get_url(code)
    if not long_url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    increment_clicks(code)
    return RedirectResponse(url=long_url)

@app.delete("/{code}")
def remove_url(code: str):
    deleted = delete_url(code)
    if not deleted:
        raise HTTPException(status_code=404, detail="Short code not found")
    return {"message": f"Short URL '{code}' deleted successfully"}

handler = Mangum(app)