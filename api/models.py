"""
Pydantic models for API request and response validation.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class NegotiateRequest(BaseModel):
    """Request model for price negotiation endpoint."""
    title: str = Field(..., description="Product title")
    category: str = Field(..., description="Product category")
    brand: str = Field(..., description="Product brand")
    condition: str = Field(..., description="Product condition")
    age_months: int = Field(..., description="Age of product in months")
    asking_price: int = Field(..., description="Current asking price")
    location: str = Field(..., description="Product location")

class ModerateRequest(BaseModel):
    """Request model for chat moderation endpoint."""
    message: str = Field(..., description="Chat message to moderate")

class PriceSuggestionResponse(BaseModel):
    """Response model for price suggestion."""
    fair_price_range: Optional[str] = Field(None, description="Suggested price range")
    reasoning: Optional[str] = Field(None, description="Reasoning for the suggestion")
    error: Optional[str] = Field(None, description="Error message if any")

class ModerationResponse(BaseModel):
    """Response model for chat moderation."""
    status: str = Field(..., description="Moderation status")
    reason: Optional[str] = Field(None, description="Reason for the status")
    error: Optional[str] = Field(None, description="Error message if any")

class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str = Field(..., description="Service status")
    message: str = Field(..., description="Status message")
    llm_available: bool = Field(..., description="Whether LLM is available")
