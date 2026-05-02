from pydantic import BaseModel, Field
from typing import List


class FeatureAttribution(BaseModel):
    feature_name: str
    importance: float
    direction: str
    explanation: str


class PredictionResult(BaseModel):
    video_id: str
    risk_score: float
    risk_level: str
    predicted_backfire_index: float
    feature_attributions: List[FeatureAttribution] = Field(default_factory=list)
    model_name: str = "demo-risk-predictor"
