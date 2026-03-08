from fastapi import FastAPI

app = FastAPI(title="Multi-DB Basic API")


@app.get("/health")
def health() -> dict:
    """Health check endpoint."""
    return {"ok": True, "data": {"status": "ok"}, "error": None}