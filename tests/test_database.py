import json

from app.database.db import SessionLocal
from app.database.models import AuditLog


print("=" * 70)
print("DATABASE AUDIT LOG TEST")
print("=" * 70)


db = SessionLocal()

try:

    audit_log = AuditLog(
        question="Test question from SITOps AI",
        answer="This is a test audit record.",
        tools_used=json.dumps(
            [
                "incident_lookup",
                "policy_search",
            ]
        ),
        sources=json.dumps(
            [
                "[Source: incident_management.md]"
            ]
        ),
    )

    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)

    print()
    print("Audit log created successfully.")
    print()
    print("ID:")
    print(audit_log.id)

    print()
    print("Question:")
    print(audit_log.question)

    print()
    print("Answer:")
    print(audit_log.answer)

    print()
    print("Tools:")
    print(audit_log.tools_used)

    print()
    print("Sources:")
    print(audit_log.sources)

finally:

    db.close()