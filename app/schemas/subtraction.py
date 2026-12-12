"""Schemas for subtraction requests and responses."""

from pydantic import BaseModel


class SubtractionRequest(BaseModel):
    a: float
    b: float


class SubtractionResponse(BaseModel):
    result: float
