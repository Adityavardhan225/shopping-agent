"""
Pydantic models for the Universal Shopping Agent search functionality.

These models define the data structures for:
- Search requests from users
- Product results from various platforms
- Price comparisons across platforms
- User preferences for personalization
"""

from datetime import datetime
from typing import List, Optional, Literal

from pydantic import BaseModel, Field


# =============================================================================
# REQUEST MODELS
# =============================================================================


class SearchRequest(BaseModel):
    """
    Request model for searching products across multiple platforms.
    
    Attributes:
        items: List of item names/queries to search for
        lat: User's latitude for location-based delivery estimates
        lng: User's longitude for location-based delivery estimates
        budget: Optional maximum total budget for all items
        max_delivery_minutes: Optional maximum acceptable delivery time
        category: Product category (grocery, fashion, electronics, general)
    """
    items: List[str] = Field(..., description="List of item names to search for")
    lat: float = Field(..., description="User's latitude for delivery estimation")
    lng: float = Field(..., description="User's longitude for delivery estimation")
    budget: Optional[float] = Field(None, description="Maximum total budget in INR")
    max_delivery_minutes: Optional[int] = Field(
        None, 
        description="Maximum acceptable delivery time in minutes"
    )
    category: Literal["grocery", "fashion", "electronics", "general"] = Field(
        default="grocery",
        description="Product category to search in"
    )


# =============================================================================
# RESULT MODELS
# =============================================================================


class ProductResult(BaseModel):
    """
    Represents a single product result from a platform.
    
    Contains all relevant product information including pricing,
    availability, delivery details, and ratings.
    """
    platform: str = Field(..., description="Platform name (e.g., 'blinkit', 'zepto', 'amazon')")
    product_id: str = Field(..., description="Unique product identifier on the platform")
    name: str = Field(..., description="Product name/title")
    price: float = Field(..., description="Current selling price in INR")
    mrp: Optional[float] = Field(None, description="Maximum retail price in INR")
    discount_pct: Optional[float] = Field(None, description="Discount percentage off MRP")
    pack_size: str = Field(..., description="Pack size (e.g., '1kg', '500ml', 'Pack of 3')")
    unit_price: float = Field(..., description="Price per standard unit for comparison")
    unit: str = Field(..., description="Standard unit for comparison (e.g., 'kg', 'L', 'piece')")
    in_stock: bool = Field(..., description="Whether the product is currently in stock")
    delivery_eta_minutes: Optional[int] = Field(
        None, 
        description="Estimated delivery time in minutes"
    )
    delivery_fee: Optional[float] = Field(None, description="Delivery fee in INR")
    image_url: Optional[str] = Field(None, description="Product image URL")
    rating: Optional[float] = Field(None, ge=0, le=5, description="Product rating (0-5)")
    review_count: Optional[int] = Field(None, ge=0, description="Number of reviews")
    category: str = Field(..., description="Product category")


class ItemComparison(BaseModel):
    """
    Comparison results for a single item across multiple platforms.
    
    Groups all ProductResults for a single search query and includes
    AI-generated insights about quality and reviews.
    """
    item_query: str = Field(..., description="Original search query for this item")
    results: List[ProductResult] = Field(
        default_factory=list,
        description="List of matching products from all platforms"
    )
    review_summary: Optional[str] = Field(
        None, 
        description="AI-generated summary of product reviews"
    )
    quality_warning: Optional[str] = Field(
        None, 
        description="Warning about quality issues or concerns"
    )


# =============================================================================
# RESPONSE MODELS
# =============================================================================


class ComparisonResponse(BaseModel):
    """
    Complete comparison response with recommendations and cost analysis.
    
    This is the main response model returned by the comparison API,
    containing all comparisons and smart shopping recommendations.
    """
    comparisons: List[ItemComparison] = Field(
        ..., 
        description="List of comparisons for each requested item"
    )
    recommendation: str = Field(
        ..., 
        description="AI-generated shopping recommendation"
    )
    total_cost_split: float = Field(
        ..., 
        description="Total cost if buying best deals from multiple platforms"
    )
    total_cost_single_platform: float = Field(
        ..., 
        description="Total cost if buying all from cheapest single platform"
    )
    savings: float = Field(
        ..., 
        description="Absolute savings in INR with split strategy"
    )
    savings_pct: float = Field(
        ..., 
        description="Percentage savings with split strategy"
    )


# =============================================================================
# USER PREFERENCE MODELS
# =============================================================================


class UserPreference(BaseModel):
    """
    Stores user's learned preferences for personalized recommendations.
    
    Used to remember user's preferred brands, sizes, and platforms
    for specific product categories and items.
    """
    user_id: str = Field(..., description="Unique user identifier")
    category: str = Field(..., description="Product category (e.g., 'grocery', 'fashion')")
    item_name: str = Field(..., description="Generic item name (e.g., 'milk', 'rice')")
    preferred_brand: str = Field(..., description="User's preferred brand for this item")
    preferred_variant: str = Field(
        ..., 
        description="Preferred variant (e.g., 'toned', 'basmati')"
    )
    preferred_size: str = Field(..., description="Preferred pack size (e.g., '1L', '5kg')")
    preferred_platform: str = Field(
        ..., 
        description="Platform user typically buys this item from"
    )
    confidence: int = Field(
        ..., 
        ge=0, 
        le=100, 
        description="Confidence score (0-100) based on purchase history"
    )
    last_updated: datetime = Field(
        ..., 
        description="Timestamp when this preference was last updated"
    )