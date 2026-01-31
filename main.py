from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
import datetime, json, os

app = FastAPI()
DB = {}

@app.get("/i")
def i(request: Request):
    ip = request.headers.get("x-forwarded-for", request.client.host)
    ua = request.headers.get("user-agent", "?")
    DB[ip] = {"ip": ip, "ua": ua, "time": str(datetime.datetime.now())}
    return RedirectResponse("https://raw.githubusercontent.com/iyedmejri208-code/pixels/main/trap.gif")

@app.get("/s")
def s():
    return DB
