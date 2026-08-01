"""FastAPI application entry point."""

from fastapi import FastAPI

from src.config import settings
from src.routers import expenses_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.APP_TITLE,
        description=settings.APP_DESCRIPTION,
        version=settings.APP_VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    app.include_router(expenses_router)

    @app.get("/", tags=["Health"])
    def health_check():
        """Root endpoint - confirms the API is running."""
        return {
            "status": "healthy",
            "service": settings.APP_TITLE,
            "version": settings.APP_VERSION,
        }

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
    )
