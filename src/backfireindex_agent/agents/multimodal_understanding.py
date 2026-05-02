from typing import List

from .base import BaseAgent
from ..schemas.features import (
    MultimodalFeatureSet,
    VisualFeatures,
    AudioFeatures,
    TextFeatures,
)
from ..schemas.video import DebunkingVideoSample


class MultimodalUnderstandingAgent(BaseAgent):
    def run(self, sample: DebunkingVideoSample) -> MultimodalFeatureSet:
        title = sample.video_title.lower()
        combined_text = " ".join([sample.asr_text, sample.ocr_text, sample.caption_text, sample.description]).lower()
        comment_text = " ".join([c.text for c in sample.comments]).lower()

        visual = VisualFeatures(
            has_human_presenter="主持" in title or "专家" in combined_text,
            has_expert_identity="专家" in combined_text or "权威" in combined_text,
            has_infographic="数据" in combined_text or "图表" in combined_text,
            evidence_visual_count=1 if "证据" in combined_text or "事实" in combined_text else 0,
            scene_types=["talking_head"] if "专家" in combined_text else ["mixed"],
        )

        speech_tokens = combined_text.split()
        audio = AudioFeatures(
            speech_rate=min(max(len(speech_tokens) / 20.0, 0.5), 3.0),
            emotion_tone="negative" if any(word in combined_text for word in ["担忧", "恐吓", "危险"]) else "neutral",
            pitch_mean=0.5,
            energy_mean=0.5,
        )

        evidence_level = "high" if any(word in combined_text for word in ["权威", "实锤", "证据", "官方"]) else "medium"
        sentiment_tone = "negative" if any(word in combined_text for word in ["质疑", "不信", "辟谣失败"]) else "positive"
        text = TextFeatures(
            evidence_level=evidence_level,
            argument_structure="structured" if "." in sample.description else "loose",
            sentiment_tone=sentiment_tone,
            key_claims=[sentence.strip() for sentence in sample.description.split("。") if sentence.strip()][:3],
            topic_category="rumor_debunking",
        )

        feature_vector = [
            1.0 if visual.has_expert_identity else 0.3,
            1.0 if evidence_level == "high" else 0.6,
            len(sample.comments) / 10.0,
        ]

        metadata = {
            "title_length": str(len(sample.video_title)),
            "comment_count": str(len(sample.comments)),
        }

        return MultimodalFeatureSet(
            video_id=sample.video_id,
            visual_features=visual,
            audio_features=audio,
            text_features=text,
            feature_vector=feature_vector,
            feature_metadata=metadata,
        )
