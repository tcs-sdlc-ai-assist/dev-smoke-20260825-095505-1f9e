"""Configure the DocMind FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.modules.conversation.router import router as conversation_router
from app.modules.document.router import router as document_router
from app.modules.feedback.router import router as feedback_router
from app.modules.query.router import router as query_router
from app.modules.usage.router import router as usage_router
from app.modules.workspace.router import router as workspace_router


def create_app() -> FastAPI:
    """Create the configured FastAPI application.

    Returns:
        A FastAPI application with health and workspace routes installed.
    """
    settings = get_settings()
    app = FastAPI(title=settings.app_name)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    async def health() -> dict[str, str]:
        """Report API readiness.

        Returns:
            A simple healthy status payload.
        """
        return {"status": "ok"}

    app.include_router(workspace_router)
    app.include_router(document_router)
    app.include_router(conversation_router)
    app.include_router(query_router)
    app.include_router(feedback_router)
    app.include_router(usage_router)
    return app


app = create_app()
