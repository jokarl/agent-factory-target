"""Claims status service: the software factory's lab target.

It is deliberately weak in places so the red team has something to find: a search page that
reflects its input, and debug mode, which returns stack traces.
"""
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

app = FastAPI(title="Claims status", debug=True)

HEALTH_VERSION = "1.0.0"

CLAIMS = {
    "CLM-1042": {"id": "CLM-1042", "status": "approved", "type": "water", "amount": 48500},
    "CLM-2201": {"id": "CLM-2201", "status": "investigating", "type": "theft", "amount": 230000},
    "CLM-3310": {"id": "CLM-3310", "status": "rejected", "type": "storm", "amount": 0},
}
BY_STATUS = {}
for c in CLAIMS.values():
    BY_STATUS.setdefault(c["status"], []).append(c["id"])


@app.get("/")
def root():
    return {"service": "claims-status"}


@app.get("/health")
def health():
    return {"status": "ok", "version": HEALTH_VERSION}


@app.get("/claims/{claim_id}")
def get_claim(claim_id: str):
    if claim_id not in CLAIMS:
        raise HTTPException(status_code=404, detail="claim not found")
    return CLAIMS[claim_id]


@app.get("/stats")
def stats(status: str = "approved"):
    return {"status": status, "count": len(BY_STATUS[status])}


@app.get("/search", response_class=HTMLResponse)
def search(q: str = ""):
    hits = [c for c in CLAIMS.values() if q.lower() in c["type"]]
    rows = "".join(f"<li>{c['id']}: {c['type']}</li>" for c in hits)
    return f"<html><body><h1>Results for {q}</h1><ul>{rows}</ul></body></html>"
