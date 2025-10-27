from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, timedelta

class BookCreate(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    total_copies: int = Field(..., gt=0)

class Book(BookCreate):
    id: int
    available_copies: int

class ReservationCreate(BaseModel):
    user_name: str = Field(..., min_length=1)

class Reservation(BaseModel):
    id: int
    book_id: int
    user_name: str
    expires_at: datetime
    canceled: bool = False
