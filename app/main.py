from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.security import verify_api_key, rate_limit
from app.core.response import error, success
from app.routers import router
from app import services

app = FastAPI(title="Food Ordering Multi-DB API")


# -------- STARTUP --------
@app.on_event("startup")
def startup():
    """
    Create tables on startup.
    """
    services.init_tables()


# -------- MIDDLEWARE --------
@app.middleware("http")
async def security_middleware(request: Request, call_next):
    try:
        verify_api_key(request)
        rate_limit(request)

        response = await call_next(request)
        return response

    except Exception as e:
        # 👇 IMPORTANT: show actual error
        return JSONResponse(
            status_code=400,
            content=error(str(e))
        )


# -------- HEALTH CHECK --------
@app.get("/health")
def health():
    return success({"status": "ok"})


# -------- ROUTES --------
app.include_router(router)