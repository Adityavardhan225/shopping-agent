"""
Universal Indian Shopping Comparison and Agent API

This is the main entry point for the FastAPI application that powers
a universal shopping comparison platform for Indian e-commerce.
"""

import os
import re
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Load environment variables at startup
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    """
    # Startup
    print("🚀 Universal Shopping Agent API starting up...")
    print("📦 Ready to compare prices across Indian e-commerce platforms!")
    yield
    # Shutdown
    print("👋 Universal Shopping Agent API shutting down...")


# Create FastAPI application
app = FastAPI(
    title="Universal Shopping Agent",
    description="Universal Indian Shopping Comparison and Agent API",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS configuration
# Allow localhost:3000 for local development and any vercel.app subdomain for production
origins = [
    "http://localhost:3000",
    "https://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=r"https://.*\.vercel\.app",  # Allow any vercel.app subdomain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =============================================================================
# ROUTERS (Placeholder comments - routers will be added here)
# =============================================================================

# TODO: Add search router - handles product search across multiple platforms
# from routers import search
# app.include_router(search.router, prefix="/api/search", tags=["Search"])

# TODO: Add parse router - parses product pages and extracts structured data
# from routers import parse
# app.include_router(parse.router, prefix="/api/parse", tags=["Parse"])

# TODO: Add voice router - handles voice-based shopping commands
# from routers import voice
# app.include_router(voice.router, prefix="/api/voice", tags=["Voice"])

# TODO: Add cart router - manages shopping cart across platforms
# from routers import cart
# app.include_router(cart.router, prefix="/api/cart", tags=["Cart"])

# TODO: Add audit router - price history and audit trails
# from routers import audit
# app.include_router(audit.router, prefix="/api/audit", tags=["Audit"])

# TODO: Add alerts router - price drop alerts and notifications
# from routers import alerts
# app.include_router(alerts.router, prefix="/api/alerts", tags=["Alerts"])

# TODO: Add youtube router - product reviews from YouTube
# from routers import youtube
# app.include_router(youtube.router, prefix="/api/youtube", tags=["YouTube"])

# TODO: Add fashion router - fashion-specific features and recommendations
# from routers import fashion
# app.include_router(fashion.router, prefix="/api/fashion", tags=["Fashion"])

# =============================================================================
# ROUTES
# =============================================================================


@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        dict: Status and version information
    """
    return {
        "status": "ok",
        "version": "1.0.0"
    }


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )