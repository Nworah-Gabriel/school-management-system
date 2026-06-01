"""Application entry point — assembles the FastAPI app.

Run locally with:
    uvicorn app.main:app --reload

The interactive Swagger UI is served from the home page:
    http://127.0.0.1:8000/        (Swagger UI)
    http://127.0.0.1:8000/redoc   (ReDoc)
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.routes import students
from app.core.config import settings
from app.core.exceptions import StudentNotFoundError
from app.db.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create the database/table before serving any requests.
    init_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        description=settings.DESCRIPTION,
        version=settings.VERSION,
        lifespan=lifespan,
        # Serve the interactive Swagger UI from the home page.
        docs_url="/",
        redoc_url="/redoc",
    )

    # Translate domain exceptions into HTTP responses in one place.
    @app.exception_handler(StudentNotFoundError)
    async def student_not_found_handler(request: Request, exc: StudentNotFoundError):
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.get("/health", tags=["Health"], summary="Health check")
    def health():
        return {"status": "ok", "service": settings.PROJECT_NAME}

    app.include_router(students.router)
    return app


app = create_app()
