from pydantic import BaseModel, Field
from app.schemas.coordinates import Coordinates

class OutfitRecommendationRequest(Coordinates):
    user_id: str = Field(min_length=1)
