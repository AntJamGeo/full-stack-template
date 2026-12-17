import uvicorn
from fastapi import FastAPI

from backend.config.settings import Settings, get_settings
from backend.setup.cors import add_cors_middleware
from backend.setup.routers import add_routers


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application."""
    settings = settings or get_settings()
    app = FastAPI(title="App API", debug=settings.app.debug)
    add_cors_middleware(app, settings)
    add_routers(app)

    return app


def main() -> None:
    settings = get_settings()
    uvicorn.run(
        "backend:create_app",
        factory=True,
        host=settings.app.host,
        port=settings.app.port,
        reload=settings.app.reload,
        use_colors=settings.app.use_colors,
    )


if __name__ == "__main__":
    main()
