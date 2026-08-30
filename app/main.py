import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.players import router as players_router
from app.services.similarity import similarity_engine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler to load dataset into memory on startup."""
    logger.info("Initializing application startup...")
    try:
        similarity_engine.load_data()
        logger.info("Player dataset successfully cached in memory on startup.")
    except Exception as e:
        logger.error(f"Failed to load dataset on startup: {str(e)}")
    yield
    logger.info("Shutting down application...")


app = FastAPI(
    title="AdvantageOS - Ideal Substitute API",
    description="Football Scouting Player Similarity Search Engine API",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for Next.js/React frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(players_router)


@app.get("/health", tags=["health"])
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "cached_players": len(similarity_engine.df)}
