"""Addition API endpoints."""

from fastapi import APIRouter

from app.schemas.addition import AdditionRequest, AdditionResponse
from app.services.addition import add

router = APIRouter()


@router.get("/add", response_model=AdditionResponse, summary="Add two numbers")
def add_query(a: float, b: float) -> AdditionResponse:
    """Add two numbers passed as query parameters."""
    return AdditionResponse(result=add(a, b))


@router.post("/add", response_model=AdditionResponse, summary="Add two numbers")
def add_body(request: AdditionRequest) -> AdditionResponse:
    """Add two numbers passed in a JSON request body."""
    return AdditionResponse(result=add(request.a, request.b))
