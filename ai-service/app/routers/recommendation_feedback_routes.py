from uuid import uuid4
from fastapi import APIRouter, HTTPException
from app.contextual_bandit import ContextualBandit
from app.schemas.backend_to_ai_feedback_request import BackendToAIFeedbackRequest
from shared.schemas.feedback_type import FeedbackType
from app.schemas.weather_context_request import WeatherContextRequest

recommendation_router = APIRouter()
bandit_models = {}
pending_recommendations = {}

@recommendation_router.post("/api/recommendations")
def create_recommendation(recommendation_request: WeatherContextRequest,):
    user_id = recommendation_request.user_id
    if user_id not in bandit_models:
        bandit_models[user_id] = ContextualBandit()

    user_bandit_model = bandit_models[user_id]
    context_vector = user_bandit_model.create_context_vector(recommendation_request)
    selected_outfit_code = user_bandit_model.choose_outfit(context_vector)

    recommendation_id = str(uuid4())

    pending_recommendations[recommendation_id] = {
        "user_id": user_id,
        "outfit_code": selected_outfit_code,
        "context_vector": context_vector,
    }

    selected_outfit_pieces = user_bandit_model.outfit_options[selected_outfit_code]

    return {
        "recommendation_id": recommendation_id,
        "outfit_code": selected_outfit_code,
        "outfit_pieces": selected_outfit_pieces,
    }


@recommendation_router.post("/api/feedback")
def submit_feedback(feedback_request: BackendToAIFeedbackRequest):
    recommendation_id = feedback_request.recommendation_id

    if recommendation_id not in pending_recommendations:
        raise HTTPException(status_code=404, detail="Öneri bulunamadı veya daha önce işlendi")

    recommendation_data = pending_recommendations[recommendation_id]

    user_id = recommendation_data["user_id"]
    outfit_code = recommendation_data["outfit_code"]
    context_vector = recommendation_data["context_vector"]

    if feedback_request.feedback == FeedbackType.JUST_RIGHT:
        reward = 1.0
    else:
        reward = -1.0

    user_bandit_model = bandit_models[user_id]

    user_bandit_model.learn_from_feedback(outfit_code=outfit_code,
                                          context_vector=context_vector,
                                          reward=reward,)

    del pending_recommendations[recommendation_id]

    return{
        "status": "feedback_received",
        "user_id": user_id,
        "outfit_code": outfit_code,
        "reward": reward,
    }








