from pydantic import BaseModel, Field
from typing import Optional, Any

class OrderRequest(BaseModel):
    customer_name: str = Field(...)
    product_code: str = Field(...)
    total_amount: float = Field(..., ge=0)
    status: str = Field(...)

class APIResponse(BaseModel):
    statusCode: int
    error: Optional[Any] = None
    message: str
    data: Optional[Any] = None