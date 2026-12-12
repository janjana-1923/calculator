"""Application entry point for the calculator API."""

from fastapi import FastAPI
from fastapi.responses import Response

from app.api.v1.router import api_router
from app.schemas.addition import AdditionRequest, AdditionResponse
from app.services.addition import add

app = FastAPI(title="Calculator API", description="An API for addition and subtraction.", version="1.0.0")
app.include_router(api_router)


@app.get("/", tags=["root"], summary="API welcome page")
def root() -> dict[str, str]:
    """Show where to find the API documentation and calculator endpoints."""
    return {
        "message": "Welcome to the Calculator API",
        "docs": "/docs",
        "addition_endpoint": "/api/v1/add",
        "subtraction_endpoint": "/api/v1/subtract",
    }


@app.post("/", response_model=AdditionResponse, include_in_schema=False)
def add_at_root(request: AdditionRequest) -> AdditionResponse:
    """Allow addition requests sent to the server root URL."""
    return AdditionResponse(result=add(request.a, request.b))


@app.get("/favicon.ico", include_in_schema=False)
def favicon() -> Response:
    """Return an empty response so browsers do not log a missing favicon."""
    return Response(status_code=204)
