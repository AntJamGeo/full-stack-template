from typing import Annotated, Any

from pydantic import BeforeValidator
from pydantic_settings import NoDecode


def split_comma(value: Any) -> Any:
    if isinstance(value, str):
        return [item.strip() for item in value.split(",") if item.strip()]
    return value


CommaSeparated = Annotated[
    list[str],
    NoDecode,
    BeforeValidator(split_comma),
]
