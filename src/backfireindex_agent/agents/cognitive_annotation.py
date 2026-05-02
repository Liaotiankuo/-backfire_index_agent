from collections import Counter
from typing import Dict, Any

from .base import BaseAgent
from ..schemas.annotation import CognitiveAnnotationResult, CognitiveLabel, CognitiveCategory
from ..schemas.video import DebunkingVideoSample


class CognitiveAnnotationAgent(BaseAgent):
    def run(self, sample: DebunkingVideoSample) -> CognitiveAnnotationResult:
        labels = []
        counter: Dict[CognitiveCategory, int] = Counter()

        for comment in sample.comments:
            text = comment.text.lower()
            if any(keyword in text for keyword in ["支持", "同意", "赞同"]):
                category = CognitiveCategory.FULLY_CONVINCED
            elif any(keyword in text for keyword in ["理解", "不错", "有道理"]):
                category = CognitiveCategory.SUPPLEMENTARY_AGREEMENT
            elif any(keyword in text for keyword in ["为什么", "怎么", "请问"]):
                category = CognitiveCategory.REASONABLE_QUESTIONING
            elif any(keyword in text for keyword in ["不信", "假的", "骗人"]):
                category = CognitiveCategory.TYPICAL_BACKFIRE
            else:
                category = CognitiveCategory.NEUTRAL_OBSERVATION

            counter[category] += 1
            labels.append(
                CognitiveLabel(
                    comment_id=comment.comment_id,
                    category=category,
                    confidence=0.8,
                    rationale=f"Keyword-based label for: {comment.text[:40]}",
                )
            )

        total = max(len(sample.comments), 1)
        distribution = {category: count / total for category, count in counter.items()}
        backfire_score = (
            counter.get(CognitiveCategory.TYPICAL_BACKFIRE, 0) * 1.0
            + counter.get(CognitiveCategory.REASONABLE_QUESTIONING, 0) * 0.5
        ) / total

        return CognitiveAnnotationResult(
            video_id=sample.video_id,
            labels=labels,
            category_distribution=distribution,
            backfire_index=min(max(backfire_score, 0.0), 1.0),
        )
