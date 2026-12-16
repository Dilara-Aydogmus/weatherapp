from pydantic import BaseModel, Field
from app.schemas.feedback_type import FeedbackType

class FeedbackRequest(BaseModel):
    recommendation_id: str = Field(min_length=1,)
    feedback: FeedbackType = Field()