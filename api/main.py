"""
Mercado Goiano Analytics - API.
Transforma dados brutos do CAGED em inteligência acionável via REST.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import API_TITLE, API_VERSION
from api.routers import analytics, pipeline

app = FastAPI(
    title=API_TITLE,
    version=API_VERSION,
    description="API para métricas e dados do mercado de trabalho em Goiás (CAGED).",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analytics.router)
app.include_router(pipeline.router)


@app.get("/")
def root():
    return {
        "name": API_TITLE,
        "version": API_VERSION,
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health():
    return {"status": "ok"}
