from fastapi import FastAPI

from app.api.routes.incidents import router as incident_router
from app.api.routes.assets import router as asset_router
from app.api.routes.policies import router as policy_router
from app.api.routes.chat import router as chat_router
from app.api.routes.audit import router as audit_router


app = FastAPI(
    title="SITOps AI",
    description="Agentic RAG-powered IT Operations Copilot",
    version="1.0.0",
)


app.include_router(incident_router)
app.include_router(asset_router)
app.include_router(policy_router)
app.include_router(chat_router)
app.include_router(audit_router)


@app.get("/")
def root():
    return {
        "message": "SITOps AI API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "SITOps AI"
    }