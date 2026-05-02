from enum import Enum
from pydantic import BaseModel, Field
from typing import List, Dict


class CognitiveCategory(str, Enum):
    FULLY_CONVINCED = "fully_convinced"
    SUPPLEMENTARY_AGREEMENT = "supplementary_agreement"
    NEUTRAL_OBSERVATION = "neutral_observation"
    REASONABLE_QUESTIONING = "reasonable_questioning"
    VALUE_BASED_REBUTTAL = "value_based_rebuttal"
    TYPICAL_BACKFIRE = "typical_backfire"


class CognitiveLabel(BaseModel):
    comment_id: str
    category: CognitiveCategory
    confidence: float
    rationale: str = ""


class CognitiveAnnotationResult(BaseModel):
    video_id: str
    labels: List[CognitiveLabel]
    category_distribution: Dict[CognitiveCategory, float]
    backfire_index: float
