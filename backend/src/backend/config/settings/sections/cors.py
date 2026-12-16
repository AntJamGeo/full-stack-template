from pydantic import Field
from pydantic_settings import BaseSettings

from backend.config.settings.parsing.comma_separated import CommaSeparated


class CorsSettings(BaseSettings):
    origins: CommaSeparated = Field(default_factory=list)
