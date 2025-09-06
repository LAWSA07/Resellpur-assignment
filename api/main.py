"""
FastAPI application for Resellpur AI Marketplace Agents.
Provides REST API endpoints for price suggestion and chat moderation.
"""

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import nest_asyncio

from api.models import (
    NegotiateRequest, 
    ModerateRequest, 
    PriceSuggestionResponse, 
    ModerationResponse,
    HealthResponse
)
from agents import price_suggester, chat_moderator, llm_client
from config import config

# Apply nest_asyncio patch for running in Jupyter/notebook environments
nest_asyncio.apply()

# Initialize FastAPI app
app = FastAPI(
    title=config.API_TITLE,
    description=config.API_DESCRIPTION,
    version=config.API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint to check API health and status."""
    return HealthResponse(
        status="healthy",
        message="Resellpur AI Agents API is running",
        llm_available=llm_client.is_available()
    )

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint.
    
    Returns the current status of the API service and LLM availability.
    """
    return HealthResponse(
        status="healthy",
        message="Resellpur AI Agents API is operational",
        llm_available=llm_client.is_available()
    )

@app.post("/negotiate", response_model=PriceSuggestionResponse)
async def negotiate_endpoint(request: NegotiateRequest):
    """
    Get intelligent price suggestion for a second-hand product.
    
    This endpoint analyzes product details (category, brand, age, condition, location)
    and incorporates real-world market intelligence to provide a fair price range
    suggestion with detailed reasoning.
    
    Args:
        request: Product details including title, category, brand, condition, age, price, and location
        
    Returns:
        PriceSuggestionResponse: Fair price range and reasoning for the suggestion
    """
    try:
        # Convert request to pandas Series for compatibility with existing agent
        product_record = pd.Series({
            'title': request.title,
            'category': request.category,
            'brand': request.brand,
            'condition': request.condition,
            'age_months': request.age_months,
            'asking_price': request.asking_price,
            'location': request.location
        })
        
        # Get price suggestion from agent
        suggestion = price_suggester.get_price_suggestion(product_record)
        
        # Handle errors
        if "error" in suggestion:
            raise HTTPException(
                status_code=500, 
                detail=f"Price suggestion failed: {suggestion['error']}"
            )
        
        return PriceSuggestionResponse(
            fair_price_range=suggestion.get("fair_price_range"),
            reasoning=suggestion.get("reasoning"),
            error=suggestion.get("error")
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

@app.post("/moderate", response_model=ModerationResponse)
async def moderate_endpoint(request: ModerateRequest):
    """
    Moderate chat messages for safety and policy compliance.
    
    This endpoint uses a hybrid approach for optimal performance:
    1. Fast regex-based detection for mobile numbers (instant response)
    2. LLM-based semantic analysis for abuse and spam detection
    
    Args:
        request: Chat message to moderate
        
    Returns:
        ModerationResponse: Moderation status (Safe/Abusive/Spam/Mobile Number) with reasoning
    """
    try:
        # Get moderation result from agent
        result = chat_moderator.moderate_message(request.message)
        
        # Handle errors
        if "error" in result:
            raise HTTPException(
                status_code=500,
                detail=f"Moderation failed: {result['error']}"
            )
        
        return ModerationResponse(
            status=result.get("status"),
            reason=result.get("reason"),
            error=result.get("error")
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

def run_server(host: str = None, port: int = None):
    """
    Run the FastAPI server.
    
    Args:
        host: Server host (defaults to config)
        port: Server port (defaults to config)
    """
    host = host or config.API_HOST
    port = port or config.API_PORT
    
    print(f"Starting Resellpur AI Agents API server...")
    print(f"Server will be available at: http://{host}:{port}")
    print(f"API documentation: http://{host}:{port}/docs")
    
    uvicorn.run(
        app,
        host=host,
        port=port,
        log_level="info"
    )

if __name__ == "__main__":
    run_server()
