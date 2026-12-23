from __future__ import annotations

from typing import Any
from pydantic import BaseModel, field_serializer, field_validator

type_map = {"int": int, "float": float, "str": str, "bool": bool, "list": list, "dict": dict, "jsonb": object}

class MetricType(BaseModel):
    name: str
    description: str
    unit: str
    value_type: type
    def convert_to_type(self, value: Any) -> Any: return self.value_type(value)
    def is_numeric(self) -> bool: return self.value_type in [int, float]
    @field_serializer("value_type")
    def serialize_type(self, value: type): return value.__name__
    @field_validator("value_type", mode="before")
    @classmethod
    def validate_type(cls, value: str | type) -> Any:
        if isinstance(value, str): return type_map.get(value.strip(), value)
        return value
