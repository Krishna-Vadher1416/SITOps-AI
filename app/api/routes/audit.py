import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import SessionLocal
from app.database.models import AuditLog


router = APIRouter(
    prefix="/api/audit",
    tags=["Audit"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.get("")
def get_audit_logs(
    limit: int = 50,
    db: Session = Depends(get_db),
):
    """
    Retrieve recent SITOps AI audit logs.
    """

    logs = (
        db.query(AuditLog)
        .order_by(AuditLog.timestamp.desc())
        .limit(limit)
        .all()
    )

    results = []

    for log in logs:

        tools = []

        sources = []

        if log.tools_used:
            try:
                tools = json.loads(log.tools_used)
            except json.JSONDecodeError:
                tools = []

        if log.sources:
            try:
                sources = json.loads(log.sources)
            except json.JSONDecodeError:
                sources = []

        results.append(
            {
                "id": log.id,
                "timestamp": log.timestamp,
                "question": log.question,
                "answer": log.answer,
                "tools_used": tools,
                "sources": sources,
            }
        )

    return {
        "count": len(results),
        "logs": results,
    }