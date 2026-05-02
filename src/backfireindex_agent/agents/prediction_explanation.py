from typing import List

from .base import BaseAgent
from ..schemas.annotation import CognitiveAnnotationResult
from ..schemas.features import MultimodalFeatureSet
from ..schemas.prediction import PredictionResult, FeatureAttribution


class PredictionExplanationAgent(BaseAgent):
    def run(
        self,
        feature_set: MultimodalFeatureSet,
        annotation_result: CognitiveAnnotationResult,
    ) -> PredictionResult:
        evidence_score = 1.0 if feature_set.text_features.evidence_level == "high" else 0.6
        backfire_index = annotation_result.backfire_index

        risk_score = min(max((1.0 - evidence_score) * 0.5 + backfire_index * 0.5, 0.0), 1.0)
        if risk_score < 0.35:
            risk_level = "low"
        elif risk_score < 0.65:
            risk_level = "medium"
        else:
            risk_level = "high"

        attributions: List[FeatureAttribution] = [
            FeatureAttribution(
                feature_name="backfire_index",
                importance=0.6,
                direction="positive",
                explanation="Higher comment backfire cues increase acceptance risk.",
            ),
            FeatureAttribution(
                feature_name="evidence_level",
                importance=0.3,
                direction="negative",
                explanation="Stronger evidence lowers the risk score.",
            ),
            FeatureAttribution(
                feature_name="comment_count",
                importance=0.1,
                direction="positive",
                explanation="Higher engagement makes the risk estimate more sensitive.",
            ),
        ]

        return PredictionResult(
            video_id=feature_set.video_id,
            risk_score=round(risk_score, 3),
            risk_level=risk_level,
            predicted_backfire_index=round(backfire_index, 3),
            feature_attributions=attributions,
        )
