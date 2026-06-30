import os
import sys

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

if __package__ in {None, ""}:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.api.v1.api import router as api_router
from app.core.config import get_settings
from app.core.logging import configure_logging


def create_application() -> FastAPI:
    configure_logging()
    settings = get_settings()

    docs_url = "/api/v1/docs"
    redoc_url = "/api/v1/redoc"
    openapi_url = "/api/v1/openapi.json"

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        openapi_url=openapi_url,
        docs_url=docs_url,
        redoc_url=redoc_url,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    from app.middleware.audit import AuditLoggingMiddleware

    app.add_middleware(AuditLoggingMiddleware)

    original_openapi = app.openapi

    def custom_openapi():
        if app.openapi_schema:
            return app.openapi_schema

        openapi_schema = original_openapi()
        openapi_schema.setdefault("tags", [])
        openapi_schema.setdefault("components", {}).setdefault("schemas", {})
        return openapi_schema

    app.openapi = custom_openapi

    @app.get("/")
    def root() -> dict:
        return {"message": "Welcome to the NileVoice API"}

    app.include_router(api_router, prefix="/api/v1")

    return app


app = create_application()


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
