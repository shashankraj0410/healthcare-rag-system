from fastapi import FastAPI

from app.api.routes import (
    router
)

app = FastAPI(
    title=
        "Healthcare RAG API",

    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api"
)


@app.get("/")
def health():

    return {
        "status": "healthy"
    }