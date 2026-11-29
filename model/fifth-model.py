from pydantic import BaseModel, Field, computed_field
from typing import List, Dict, Optional


class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(..., ge=1)
    rates: float


    @computed_field
    @property
    def calculate_rates(self) -> float:
        return self.nights * self.rates




