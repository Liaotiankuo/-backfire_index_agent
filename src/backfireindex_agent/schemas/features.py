from pydantic import BaseModel, Field
from typing import List, Dict


class VisualFeatures(BaseModel):
    has_human_presenter: bool = False
    has_expert_identity: bool = False
    has_infographic: bool = False
    evidence_visual_count: int = 0
    scene_types: List[str] = Field(default_factory=list)


class AudioFeatures(BaseModel):
    speech_rate: float = 0.0
    emotion_tone: str = "neutral"
    pitch_mean: float = 0.0
    energy_mean: float = 0.0


class TextFeatures(BaseModel):
    evidence_level: str = "unknown"
    argument_structure: str = "unknown"
    sentiment_tone: str = "neutral"
    key_claims: List[str] = Field(default_factory=list)
    topic_category: str = "unknown"


class MultimodalFeatureSet(BaseModel):
    video_id: str
    visual_features: VisualFeatures
    audio_features: AudioFeatures
    text_features: TextFeatures
    feature_vector: List[float] = Field(default_factory=list)
    feature_metadata: Dict[str, str] = Field(default_factory=dict)
