from typing import Generic, TypeVar

from pydantic import BaseModel, Field


T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    data: T
    meta: dict = Field(default_factory=dict)


class HealthResponse(BaseModel):
    status: str
    version: str
    data_mode: str
