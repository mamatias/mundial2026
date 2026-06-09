from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field


class PredictionBase(BaseModel):
    predicted_local_goals: Optional[int] = None
    predicted_visitor_goals: Optional[int] = None
    predicted_result: Optional[Literal["LOCAL", "VISITOR", "DRAW"]]
    predicted_classified: Optional[str] = None


class PredictionCreate(PredictionBase):
    encounter_id: str = Field(..., min_length=1)


class PredictionUpdate(PredictionBase):
    pass


class PredictionOut(PredictionBase):
    id: int
    encounter_id: str
    created_at: datetime

    class Config:
        from_attributes = True
