from pydantic_settings import BaseSettings


class AppSettings(BaseSettings):
    """Application settings."""

    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = False
    use_colors: bool | None = None
