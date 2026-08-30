from fastapi import APIRouter, Query

from app.tools.policy_tool import search_policies


router = APIRouter(
    prefix="/api/policies",
    tags=["Policies"]
)


@router.get("/search")
def search_policy(
    query: str = Query(
        ...,
        description="Natural-language question or query about company policies"
    )
):
    result = search_policies(query)

    return {
        "query": query,
        "results": result
    }