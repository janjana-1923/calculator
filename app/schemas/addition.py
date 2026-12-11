"""Schemas for addition requests and responses."""

from pydantic import BaseModel


class AdditionRequest(BaseModel):
    a: float
    b: float


class AdditionResponse(BaseModel):
    result: float
