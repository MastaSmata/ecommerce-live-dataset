import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

from core.config import DATASETS, get_settings
from services.dataset_loader import get_dataset
from core.logger import get_logger

logger = get_logger("api")
settings = get_settings()


# Graceful shutdown handling
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events"""
    logger.info(f"Starting FastAPI app in {settings.environment} mode")
    yield
    logger.info("Shutting down gracefully...")
    await asyncio.sleep(1)  # Allow pending requests to complete


# Create FastAPI app with lifespan context
app = FastAPI(
    title=settings.app_title,
    version=settings.app_version,
    docs_url="/docs" if settings.docs_enabled else None,
    redoc_url="/redoc" if settings.docs_enabled else None,
    lifespan=lifespan,
)


# Security middleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.allowed_hosts)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)


# Custom exception handlers
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handle uncaught exceptions gracefully"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "type": "internal_error"},
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions"""
    logger.warning(f"HTTP exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )


# Health check endpoint
@app.get("/health", tags=["health"])
def health():
    """Health check endpoint for monitoring"""
    return {
        "status": "ok",
        "environment": settings.environment,
        "version": settings.app_version,
    }


# Main data endpoint
@app.get("/data/{dataset}", tags=["data"])
def fetch_dataset(dataset: str):
    """
    Fetch a dataset by name

    Available datasets:
    - sales, returns, marketing, inventory
    - products, customers, channels, campaigns
    """

    if dataset not in DATASETS:
        logger.warning(f"Invalid dataset requested: {dataset}")
        raise HTTPException(
            status_code=404,
            detail=f"Dataset '{dataset}' not found. Available: {list(DATASETS.keys())}",
        )

    try:
        df = get_dataset(DATASETS[dataset])

        if df is None:
            logger.error(f"Failed to load dataset: {dataset}")
            raise HTTPException(status_code=500, detail="Data load failure")

        return {
            "dataset": dataset,
            "rows": len(df),
            "columns": list(df.columns),
            "data": df.to_dict(orient="records"),
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(
            f"Unexpected error loading dataset {dataset}: {str(e)}", exc_info=True
        )
        raise HTTPException(status_code=500, detail="Failed to process request")


def run_app(host: str = "0.0.0.0", port: int = 8080):
    """Run the FastAPI application on the specified host and port."""
    import uvicorn

    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    run_app()
