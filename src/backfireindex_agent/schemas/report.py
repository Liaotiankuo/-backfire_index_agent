from pydantic import BaseModel, Field
from typing import List


class StrategyReport(BaseModel):
    video_id: str
    title: str
    summary: str
    backfire_index: float
    risk_score: float
    risk_level: str
    key_findings: List[str] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
    markdown_report: str = ""
