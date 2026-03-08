from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.security import verify_api_key, rate_limit
from app.core.response import error, success
from app.routers import router
from app import services

app = FastAPI(title="Multi-DB Basic API")


@app.on_event("startup")
def startup():
    try:
        services.init_tables()
    except Exception:
        pass


@app.middleware("http")
async def security_middleware(request: Request, call_next):
    try:
        verify_api_key(request)
        rate_limit(request)
        return await call_next(request)
    except Exception as e:
        return JSONResponse(status_code=400, content=error(str(e)))


@app.get("/health")
def health():
    return success({"status": "ok"})


# IMPORTANT
app.include_router(router)