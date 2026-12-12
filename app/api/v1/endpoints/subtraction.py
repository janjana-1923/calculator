"""Subtraction API endpoints."""

from fastapi import APIRouter

from app.schemas.subtraction import SubtractionRequest, SubtractionResponse
from app.services.subtraction import subtract

router = APIRouter()


@router.get("/subtract", response_model=SubtractionResponse, summary="Subtract two numbers")
def subtract_query(a: float, b: float) -> SubtractionResponse:
    """Subtract two numbers passed as query parameters."""
    return SubtractionResponse(result=subtract(a, b))


@router.post("/subtract", response_model=SubtractionResponse, summary="Subtract two numbers")
def subtract_body(request: SubtractionRequest) -> SubtractionResponse:
    """Subtract two numbers passed in a JSON request body."""
    return SubtractionResponse(result=subtract(request.a, request.b))
