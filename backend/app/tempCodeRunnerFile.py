# free signals: https://194-242-56-10.sslip.io/m/gh
from fastapi import FastAPI

app = FastAPI(title="ACCAI API", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "accai-backend"}
