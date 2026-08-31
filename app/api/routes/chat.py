import json

from fastapi import APIRouter, HTTPException

from app.api.schemas.chat import ChatRequest, ChatResponse
from app.agent.agent import agent

from app.database.db import SessionLocal
from app.database.models import AuditLog
from app.validation.validator import validate_response


router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"],
)


@router.post(
    "",
    response_model=ChatResponse,
)
def chat(request: ChatRequest):

    db = SessionLocal()

    try:

        # --------------------------------------------------
        # Run Agent
        # --------------------------------------------------

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": request.message,
                    }
                ]
            }
        )

        messages = result.get("messages", [])

        if not messages:
            raise HTTPException(
                status_code=500,
                detail="Agent returned no messages.",
            )

        # --------------------------------------------------
        # Extract Final Answer
        # --------------------------------------------------

        final_message = messages[-1]

        answer = final_message.content

        # Gemini may return structured content blocks
        # instead of a plain string.
        if isinstance(answer, list):
            text_parts = []

            for block in answer:
                if isinstance(block, dict):
                    text = block.get("text")

                    if text:
                        text_parts.append(text)
                elif isinstance(block, str):
                    text_parts.append(block)

            answer = "\n".join(text_parts)

        # Ensure the answer is always stored as a string.
        answer = str(answer)

        # --------------------------------------------------
        # Extract Tools Used
        # --------------------------------------------------

        tools_used = []

        for message in messages:

            if hasattr(message, "name") and message.name:

                if message.name not in tools_used:
                    tools_used.append(message.name)

        # --------------------------------------------------
        # Extract Sources
        # --------------------------------------------------

        sources = []

        for message in messages:

            content = getattr(
                message,
                "content",
                "",
            )

            if isinstance(content, str):

                for line in content.splitlines():

                    if "[Source:" in line:

                        source = line.strip()

                        if source not in sources:
                            sources.append(source)

        # --------------------------------------------------
        # Save Audit Log
        # --------------------------------------------------

        audit_log = AuditLog(
            question=request.message,
            answer=answer,
            tools_used=json.dumps(tools_used),
            sources=json.dumps(sources),
        )

        db.add(audit_log)
        db.commit()
                # --------------------------------------------------
        # Validate Agent Response
        # --------------------------------------------------

        validation = validate_response(
            question=request.message,
            answer=answer,
            sources=sources,
            tools_used=tools_used,
        )

        if not validation["valid"]:
            raise HTTPException(
                status_code=500,
                detail={
                    "message": "Agent response failed validation.",
                    "errors": validation["errors"],
                },
            )
        if validation["warnings"]:
            print(
                "Validation warnings:",
                validation["warnings"],
            )
        

        # --------------------------------------------------
        # Return API Response
        # --------------------------------------------------

        return ChatResponse(
            answer=answer,
            sources=sources,
            tools_used=tools_used,
        )

    except HTTPException:
        raise

    except Exception as exc:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Agent execution failed: {str(exc)}",
        )

    finally:

        db.close()