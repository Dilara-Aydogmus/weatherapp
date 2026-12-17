from pydantic import BaseModel, Field
from shared.schemas.feedback_type import FeedbackType

class AppToBackendFeedbackRequest(BaseModel):
    recommendation_id: str = Field(min_length=1)
    feedback: FeedbackType
