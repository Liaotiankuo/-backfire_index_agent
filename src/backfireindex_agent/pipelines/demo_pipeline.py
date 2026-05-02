from pathlib import Path
from typing import Any

from ..agents import (
    DataCollectorAgent,
    MultimodalUnderstandingAgent,
    CognitiveAnnotationAgent,
    PredictionExplanationAgent,
    StrategyGenerationAgent,
)
from ..schemas.report import StrategyReport
from ..utils.config import load_json


class DemoPipeline:
    def __init__(self, config: dict | None = None):
        self.config = config or {}
        self.data_collector = DataCollectorAgent(self.config.get("data_collector"))
        self.multimodal_agent = MultimodalUnderstandingAgent(self.config.get("multimodal_agent"))
        self.annotation_agent = CognitiveAnnotationAgent(self.config.get("annotation_agent"))
        self.prediction_agent = PredictionExplanationAgent(self.config.get("prediction_agent"))
        self.strategy_agent = StrategyGenerationAgent(self.config.get("strategy_agent"))

    def run(self, source: str | dict) -> StrategyReport:
        raw_input = source
        if isinstance(source, str) and Path(source).exists():
            raw_input = load_json(source)

        sample = self.data_collector.run(raw_input)
        feature_set = self.multimodal_agent.run(sample)
        annotation_result = self.annotation_agent.run(sample)
        prediction_result = self.prediction_agent.run(feature_set, annotation_result)
        strategy_report = self.strategy_agent.run(sample, feature_set, annotation_result, prediction_result)
        return strategy_report
