from typing import List

from .base import BaseAgent
from ..schemas.annotation import CognitiveAnnotationResult
from ..schemas.prediction import PredictionResult
from ..schemas.report import StrategyReport
from ..schemas.video import DebunkingVideoSample
from ..schemas.features import MultimodalFeatureSet


class StrategyGenerationAgent(BaseAgent):
    def run(
        self,
        sample: DebunkingVideoSample,
        feature_set: MultimodalFeatureSet,
        annotation_result: CognitiveAnnotationResult,
        prediction_result: PredictionResult,
    ) -> StrategyReport:
        recommendations: List[str] = []
        findings: List[str] = []

        findings.append(
            f"预测风险等级为 {prediction_result.risk_level}，风险分数 {prediction_result.risk_score}."
        )
        findings.append(
            f"逆火指数为 {prediction_result.predicted_backfire_index}，评论中存在 {len(annotation_result.labels)} 条认知标签。"
        )

        if prediction_result.risk_level == "high":
            recommendations.append("降低争议性表述，避免直接指责目标受众。")
            recommendations.append("增强权威证据或官方来源以增强信任感。")
        elif prediction_result.risk_level == "medium":
            recommendations.append("优化表达节奏，增加明确的正向引导。")
            recommendations.append("提供实证示例，减少模糊表述。")
        else:
            recommendations.append("保留当前结构，并继续关注评论区反馈。")
            recommendations.append("补充更多解释性细节以进一步增强信息接纳。")

        if feature_set.text_features.sentiment_tone == "negative":
            recommendations.append("避免过度负面语气，采用更平和的陈述方式。")

        report_lines = [
            f"# BackfireIndex-Agent Demo 报告",
            f"- 视频标题: {sample.video_title}",
            f"- 风险等级: {prediction_result.risk_level}",
            f"- 风险分数: {prediction_result.risk_score}",
            f"- 逆火指数: {prediction_result.predicted_backfire_index}",
            "",
            "## 关键发现",
        ]
        report_lines.extend([f"- {item}" for item in findings])
        report_lines.append("")
        report_lines.append("## 策略建议")
        report_lines.extend([f"- {item}" for item in recommendations])

        return StrategyReport(
            video_id=sample.video_id,
            title=sample.video_title,
            summary="A demo strategy report based on backfire risk and feature analysis.",
            backfire_index=prediction_result.predicted_backfire_index,
            risk_score=prediction_result.risk_score,
            risk_level=prediction_result.risk_level,
            key_findings=findings,
            recommendations=recommendations,
            markdown_report="\n".join(report_lines),
        )
