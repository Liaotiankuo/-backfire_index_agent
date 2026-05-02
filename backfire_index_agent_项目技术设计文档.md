# BackfireIndex-Agent 项目技术设计文档

## 0. 文档信息

| 项目项 | 内容 |
|---|---|
| 项目名称 | BackfireIndex-Agent |
| 中文名称 | 逆火指数 Agent：面向短视频辟谣有效性的多模态预测与策略生成系统 |
| 项目类型 | Python AI Agent 原型项目 |
| 核心目标 | 从“识别谣言真假”升级为“预测辟谣内容是否真正被受众接受” |
| 主要场景 | 短视频舆情治理、政务辟谣、媒体辟谣、平台内容治理、企业危机公关 |
| 项目阶段 | GitHub Demo / Prototype / Research-driven Engineering Project |
| 推荐 Python 版本 | Python 3.10+ |
| 推荐许可证 | MIT License |

---

## 1. 项目定位

BackfireIndex-Agent 是一个面向短视频辟谣内容的多 Agent 分析原型系统。传统辟谣系统通常关注“谣言是否为假”或“辟谣视频传播热度如何”，但在真实短视频平台中，辟谣内容即使获得高播放量，也可能引发用户反感、质疑甚至强化原有错误信念，即所谓“逆火效应”。

本项目将研究目标从“谣言识别”推进到“辟谣有效性预测”，通过多 Agent 工作流自动完成短视频数据结构化、多模态特征抽取、评论认知状态标注、逆火指数计算、接受风险预测和策略建议生成。

项目面向 GitHub 展示时，应突出以下关键词：

- Agentic Workflow
- Multimodal Understanding
- LLM-based Cognitive Annotation
- Backfire Index
- Debunking Effectiveness Prediction
- Explainable Strategy Generation

---

## 2. 项目核心问题

### 2.1 业务痛点

短视频平台中的辟谣内容存在三类典型问题：

1. **热度不等于信服**：播放量、点赞量、转发量无法代表用户真的接受辟谣内容。
2. **评论区存在逆火风险**：部分用户会因为辟谣语气、证据不足、权威压迫感等原因产生更强烈抵触。
3. **创作者缺少发布前评估工具**：辟谣视频发布前难以判断其表达方式是否可能引发反效果。

### 2.2 技术问题

本项目需要解决以下技术问题：

1. 如何将短视频、评论区和互动数据统一转换为结构化输入？
2. 如何从视觉、音频、文本、互动等维度提取可计算特征？
3. 如何使用 LLM 对评论中的认知状态进行细粒度标注？
4. 如何计算一个可解释的“逆火指数”？
5. 如何基于多模态特征预测辟谣接受风险？
6. 如何生成对创作者真正可执行的优化建议？

---

## 3. 系统总体架构

### 3.1 五层 Agent 工作流

系统由五个核心 Agent 组成：

```text
输入数据
  ↓
Agent 1: DataCollectorAgent 数据采集与清洗
  ↓
Agent 2: MultimodalUnderstandingAgent 多模态理解
  ↓
Agent 3: CognitiveAnnotationAgent 评论认知标注
  ↓
Agent 4: PredictionExplanationAgent 预测与解释
  ↓
Agent 5: StrategyGenerationAgent 策略生成
  ↓
输出报告
```

### 3.2 Agent 职责总览

| Agent | 类名 | 核心职责 | 输入 | 输出 |
|---|---|---|---|---|
| Agent 1 | `DataCollectorAgent` | 加载、清洗、标准化视频与评论数据 | 原始 JSON / CSV / Demo 输入 | `DebunkingVideoSample` |
| Agent 2 | `MultimodalUnderstandingAgent` | 提取视觉、音频、文本、互动特征 | `DebunkingVideoSample` | `MultimodalFeatureSet` |
| Agent 3 | `CognitiveAnnotationAgent` | 使用 LLM 标注评论认知层级并计算逆火指数 | 评论列表 + Prompt 配置 | `CognitiveAnnotationResult` |
| Agent 4 | `PredictionExplanationAgent` | 融合特征并预测接受风险，生成归因解释 | 特征集 + 逆火指数 | `PredictionResult` |
| Agent 5 | `StrategyGenerationAgent` | 根据风险与归因生成优化策略 | 预测结果 + 特征归因 | `StrategyReport` |

---

## 4. 推荐项目目录结构

```text
backfireindex-agent/
│
├── README.md
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── .env.example
│
├── configs/
│   ├── default.yaml
│   ├── demo.yaml
│   └── prompts/
│       ├── cognitive_annotation_prompt.md
│       └── strategy_generation_prompt.md
│
├── examples/
│   ├── demo_input.json
│   ├── demo_output.json
│   └── demo_report.md
│
├── assets/
│   ├── workflow.png
│   └── demo_terminal.png
│
├── src/
│   └── backfireindex_agent/
│       ├── __init__.py
│       │
│       ├── agents/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   ├── data_collector.py
│       │   ├── multimodal_understanding.py
│       │   ├── cognitive_annotation.py
│       │   ├── prediction_explanation.py
│       │   └── strategy_generation.py
│       │
│       ├── schemas/
│       │   ├── __init__.py
│       │   ├── video.py
│       │   ├── features.py
│       │   ├── annotation.py
│       │   ├── prediction.py
│       │   └── report.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   ├── llm_client.py
│       │   ├── asr_service.py
│       │   ├── ocr_service.py
│       │   ├── vision_service.py
│       │   └── audio_service.py
│       │
│       ├── pipelines/
│       │   ├── __init__.py
│       │   └── demo_pipeline.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── risk_predictor.py
│       │   └── feature_fusion.py
│       │
│       ├── metrics/
│       │   ├── __init__.py
│       │   └── backfire_index.py
│       │
│       ├── utils/
│       │   ├── __init__.py
│       │   ├── config.py
│       │   ├── logger.py
│       │   ├── io.py
│       │   └── text.py
│       │
│       └── cli.py
│
├── scripts/
│   ├── run_demo.py
│   ├── generate_demo_report.py
│   └── validate_demo_input.py
│
└── tests/
    ├── test_backfire_index.py
    ├── test_schemas.py
    ├── test_demo_pipeline.py
    └── test_strategy_generation.py
```

---

## 5. 命名规范

### 5.1 文件命名

| 类型 | 规范 | 示例 |
|---|---|---|
| Python 文件 | 小写 + 下划线 | `data_collector.py` |
| 类名 | 大驼峰 | `DataCollectorAgent` |
| 函数名 | 小写 + 下划线 | `calculate_backfire_index()` |
| 变量名 | 小写 + 下划线 | `video_id`, `risk_score` |
| 常量名 | 全大写 + 下划线 | `DEFAULT_RISK_THRESHOLD` |
| 配置文件 | 小写 + 下划线 | `demo.yaml` |
| JSON 字段 | 小写 + 下划线 | `backfire_index`, `risk_level` |

### 5.2 统一核心变量名

| 变量名 | 类型 | 含义 |
|---|---|---|
| `video_id` | `str` | 视频唯一标识 |
| `video_title` | `str` | 视频标题 |
| `asr_text` | `str` | ASR 转写文本 |
| `ocr_text` | `str` | OCR 提取文本 |
| `caption_text` | `str` | 字幕文本 |
| `comments` | `list[Comment]` | 评论列表 |
| `interaction_stats` | `InteractionStats` | 平台互动数据 |
| `visual_features` | `VisualFeatures` | 视觉特征 |
| `audio_features` | `AudioFeatures` | 音频特征 |
| `text_features` | `TextFeatures` | 文本特征 |
| `cognitive_labels` | `list[CognitiveLabel]` | 评论认知标签 |
| `backfire_index` | `float` | 逆火指数，范围 0 到 1 |
| `risk_score` | `float` | 接受风险分数，范围 0 到 1 |
| `risk_level` | `str` | 风险等级：`low` / `medium` / `high` |
| `recommendations` | `list[str]` | 策略建议 |

---

## 6. 数据结构设计

建议使用 `pydantic` 定义数据结构，保证输入输出格式稳定。

### 6.1 视频输入结构：`schemas/video.py`

```python
from pydantic import BaseModel, Field
from typing import List, Optional, Dict


class Comment(BaseModel):
    comment_id: str
    text: str
    like_count: int = 0
    reply_count: int = 0
    created_at: Optional[str] = None


class InteractionStats(BaseModel):
    play_count: int = 0
    like_count: int = 0
    collect_count: int = 0
    share_count: int = 0
    comment_count: int = 0


class DebunkingVideoSample(BaseModel):
    video_id: str
    video_title: str
    video_url: Optional[str] = None
    cover_url: Optional[str] = None
    asr_text: str = ""
    ocr_text: str = ""
    caption_text: str = ""
    description: str = ""
    comments: List[Comment] = Field(default_factory=list)
    interaction_stats: InteractionStats = Field(default_factory=InteractionStats)
    metadata: Dict[str, str] = Field(default_factory=dict)
```

### 6.2 多模态特征结构：`schemas/features.py`

```python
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
```

### 6.3 评论认知标注结构：`schemas/annotation.py`

```python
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
```

### 6.4 预测结果结构：`schemas/prediction.py`

```python
from pydantic import BaseModel, Field
from typing import List, Dict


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
```

### 6.5 策略报告结构：`schemas/report.py`

```python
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
```

---

## 7. Agent 基类设计

文件：`agents/base.py`

```python
from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    def __init__(self, config: Dict[str, Any] | None = None):
        self.config = config or {}

    @abstractmethod
    def run(self, input_data: Any) -> Any:
        """Run the agent with input data and return structured output."""
        raise NotImplementedError
```

所有 Agent 都必须实现 `run()` 方法，保证 Pipeline 可以串联。

---

## 8. Agent 模块接口设计

### 8.1 Agent 1：数据采集与清洗

文件：`agents/data_collector.py`

```python
from pathlib import Path
from backfireindex_agent.agents.base import BaseAgent
from backfireindex_agent.schemas.video import DebunkingVideoSample


class DataCollectorAgent(BaseAgent):
    def run(self, input_path: str | Path) -> DebunkingVideoSample:
        raw_data = self.load_raw_input(input_path)
        cleaned_data = self.clean_raw_data(raw_data)
        return self.to_video_sample(cleaned_data)

    def load_raw_input(self, input_path: str | Path) -> dict:
        """Load raw demo input from JSON file."""
        pass

    def clean_raw_data(self, raw_data: dict) -> dict:
        """Remove empty fields, normalize comments and interaction stats."""
        pass

    def to_video_sample(self, cleaned_data: dict) -> DebunkingVideoSample:
        """Convert cleaned dictionary into DebunkingVideoSample schema."""
        pass
```

#### 输入

```text
examples/demo_input.json
```

#### 输出

```python
DebunkingVideoSample
```

---

### 8.2 Agent 2：多模态理解

文件：`agents/multimodal_understanding.py`

```python
from backfireindex_agent.agents.base import BaseAgent
from backfireindex_agent.schemas.video import DebunkingVideoSample
from backfireindex_agent.schemas.features import MultimodalFeatureSet


class MultimodalUnderstandingAgent(BaseAgent):
    def run(self, sample: DebunkingVideoSample) -> MultimodalFeatureSet:
        visual_features = self.extract_visual_features(sample)
        audio_features = self.extract_audio_features(sample)
        text_features = self.extract_text_features(sample)
        feature_vector = self.build_feature_vector(
            visual_features=visual_features,
            audio_features=audio_features,
            text_features=text_features,
        )
        return MultimodalFeatureSet(
            video_id=sample.video_id,
            visual_features=visual_features,
            audio_features=audio_features,
            text_features=text_features,
            feature_vector=feature_vector,
        )

    def extract_visual_features(self, sample: DebunkingVideoSample):
        """Extract visual features from metadata or demo placeholders."""
        pass

    def extract_audio_features(self, sample: DebunkingVideoSample):
        """Extract audio features from ASR text or demo placeholders."""
        pass

    def extract_text_features(self, sample: DebunkingVideoSample):
        """Extract argument structure, evidence level and topic category."""
        pass

    def build_feature_vector(self, visual_features, audio_features, text_features) -> list[float]:
        """Fuse selected multimodal features into a numeric vector."""
        pass
```

#### Demo 阶段说明

GitHub Demo 初期可以不真正处理视频文件，而是通过 `demo_input.json` 中的模拟字段生成可解释特征。后续可以接入真实 ASR、OCR、视觉模型。

---

### 8.3 Agent 3：LLM 评论认知标注

文件：`agents/cognitive_annotation.py`

```python
from backfireindex_agent.agents.base import BaseAgent
from backfireindex_agent.schemas.video import DebunkingVideoSample
from backfireindex_agent.schemas.annotation import CognitiveAnnotationResult, CognitiveLabel
from backfireindex_agent.metrics.backfire_index import calculate_backfire_index


class CognitiveAnnotationAgent(BaseAgent):
    def run(self, sample: DebunkingVideoSample) -> CognitiveAnnotationResult:
        labels = self.annotate_comments(sample)
        distribution = self.calculate_category_distribution(labels)
        backfire_index = calculate_backfire_index(labels)
        return CognitiveAnnotationResult(
            video_id=sample.video_id,
            labels=labels,
            category_distribution=distribution,
            backfire_index=backfire_index,
        )

    def annotate_comments(self, sample: DebunkingVideoSample) -> list[CognitiveLabel]:
        """Annotate each comment with a cognitive category."""
        pass

    def build_prompt(self, comment_text: str, video_context: str) -> str:
        """Build structured prompt for LLM annotation."""
        pass

    def parse_llm_response(self, response_text: str, comment_id: str) -> CognitiveLabel:
        """Parse LLM JSON response into CognitiveLabel."""
        pass

    def calculate_category_distribution(self, labels: list[CognitiveLabel]) -> dict:
        """Calculate normalized distribution of cognitive categories."""
        pass
```

#### Demo 阶段建议

为了避免 GitHub Demo 依赖真实 API Key，可以提供两种模式：

1. `mock` 模式：基于关键词规则模拟 LLM 标注。
2. `llm` 模式：用户配置 API Key 后调用真实模型。

配置字段：

```yaml
llm:
  provider: mock
  model_name: mock-cognitive-annotator
```

---

### 8.4 Agent 4：预测与解释

文件：`agents/prediction_explanation.py`

```python
from backfireindex_agent.agents.base import BaseAgent
from backfireindex_agent.schemas.features import MultimodalFeatureSet
from backfireindex_agent.schemas.annotation import CognitiveAnnotationResult
from backfireindex_agent.schemas.prediction import PredictionResult


class PredictionExplanationAgent(BaseAgent):
    def run(self, inputs: tuple[MultimodalFeatureSet, CognitiveAnnotationResult]) -> PredictionResult:
        feature_set, annotation_result = inputs
        risk_score = self.predict_risk_score(feature_set, annotation_result)
        risk_level = self.assign_risk_level(risk_score)
        attributions = self.explain_prediction(feature_set, annotation_result, risk_score)
        return PredictionResult(
            video_id=feature_set.video_id,
            risk_score=risk_score,
            risk_level=risk_level,
            predicted_backfire_index=annotation_result.backfire_index,
            feature_attributions=attributions,
        )

    def predict_risk_score(
        self,
        feature_set: MultimodalFeatureSet,
        annotation_result: CognitiveAnnotationResult,
    ) -> float:
        """Predict acceptance risk score from multimodal features and cognitive labels."""
        pass

    def assign_risk_level(self, risk_score: float) -> str:
        """Map risk score to low, medium or high."""
        pass

    def explain_prediction(self, feature_set, annotation_result, risk_score):
        """Generate feature-level explanation for the risk prediction."""
        pass
```

#### 风险等级规范

| 范围 | 风险等级 | 含义 |
|---|---|---|
| `0.00 <= score < 0.35` | `low` | 接受风险较低 |
| `0.35 <= score < 0.70` | `medium` | 存在中等质疑或逆火风险 |
| `0.70 <= score <= 1.00` | `high` | 逆火风险较高，需要重写辟谣策略 |

---

### 8.5 Agent 5：策略生成

文件：`agents/strategy_generation.py`

```python
from backfireindex_agent.agents.base import BaseAgent
from backfireindex_agent.schemas.video import DebunkingVideoSample
from backfireindex_agent.schemas.annotation import CognitiveAnnotationResult
from backfireindex_agent.schemas.prediction import PredictionResult
from backfireindex_agent.schemas.report import StrategyReport


class StrategyGenerationAgent(BaseAgent):
    def run(
        self,
        inputs: tuple[DebunkingVideoSample, CognitiveAnnotationResult, PredictionResult],
    ) -> StrategyReport:
        sample, annotation_result, prediction_result = inputs
        key_findings = self.generate_key_findings(annotation_result, prediction_result)
        recommendations = self.generate_recommendations(sample, annotation_result, prediction_result)
        markdown_report = self.render_markdown_report(
            sample=sample,
            annotation_result=annotation_result,
            prediction_result=prediction_result,
            key_findings=key_findings,
            recommendations=recommendations,
        )
        return StrategyReport(
            video_id=sample.video_id,
            title=sample.video_title,
            summary=self.generate_summary(prediction_result),
            backfire_index=annotation_result.backfire_index,
            risk_score=prediction_result.risk_score,
            risk_level=prediction_result.risk_level,
            key_findings=key_findings,
            recommendations=recommendations,
            markdown_report=markdown_report,
        )

    def generate_summary(self, prediction_result: PredictionResult) -> str:
        pass

    def generate_key_findings(self, annotation_result, prediction_result) -> list[str]:
        pass

    def generate_recommendations(self, sample, annotation_result, prediction_result) -> list[str]:
        pass

    def render_markdown_report(self, sample, annotation_result, prediction_result, key_findings, recommendations) -> str:
        pass
```

---

## 9. 逆火指数计算设计

文件：`metrics/backfire_index.py`

### 9.1 类别权重

| 评论认知类别 | 权重 | 解释 |
|---|---:|---|
| `fully_convinced` | 0.00 | 完全信服，不增加逆火风险 |
| `supplementary_agreement` | 0.10 | 基本认同，仅轻微风险 |
| `neutral_observation` | 0.30 | 中立观望，存在未转化风险 |
| `reasonable_questioning` | 0.55 | 合理质疑，说明证据链可能不足 |
| `value_based_rebuttal` | 0.80 | 基于价值观或立场反驳，风险较高 |
| `typical_backfire` | 1.00 | 明确强化原谣言，逆火风险最高 |

### 9.2 函数签名

```python
from backfireindex_agent.schemas.annotation import CognitiveLabel, CognitiveCategory


CATEGORY_WEIGHTS: dict[CognitiveCategory, float] = {
    CognitiveCategory.FULLY_CONVINCED: 0.0,
    CognitiveCategory.SUPPLEMENTARY_AGREEMENT: 0.1,
    CognitiveCategory.NEUTRAL_OBSERVATION: 0.3,
    CognitiveCategory.REASONABLE_QUESTIONING: 0.55,
    CognitiveCategory.VALUE_BASED_REBUTTAL: 0.8,
    CognitiveCategory.TYPICAL_BACKFIRE: 1.0,
}


def calculate_backfire_index(labels: list[CognitiveLabel]) -> float:
    """Calculate weighted Backfire Index from cognitive labels.

    Returns:
        A float between 0 and 1. Higher value means stronger backfire risk.
    """
    if not labels:
        return 0.0

    weighted_sum = sum(
        CATEGORY_WEIGHTS[label.category] * label.confidence
        for label in labels
    )
    confidence_sum = sum(label.confidence for label in labels)
    if confidence_sum == 0:
        return 0.0
    return round(weighted_sum / confidence_sum, 4)
```

---

## 10. Demo 输入输出规范

### 10.1 Demo 输入文件

文件：`examples/demo_input.json`

```json
{
  "video_id": "demo_001",
  "video_title": "网传某食品会致癌？专家回应",
  "video_url": "https://example.com/demo-video",
  "cover_url": "https://example.com/demo-cover.jpg",
  "asr_text": "最近网上有人说这种食品会致癌，其实这个说法缺乏科学依据。我们需要看检测报告和剂量条件。",
  "ocr_text": "权威辟谣｜科学解释｜检测报告",
  "caption_text": "食品致癌传言不实，专家提醒应理性看待剂量和证据。",
  "description": "本视频用于演示多模态辟谣有效性预测工作流。",
  "comments": [
    {
      "comment_id": "c001",
      "text": "讲得挺清楚，原来之前被骗了",
      "like_count": 12,
      "reply_count": 1
    },
    {
      "comment_id": "c002",
      "text": "为什么每次出事都说是谣言？感觉还是不可信",
      "like_count": 45,
      "reply_count": 6
    },
    {
      "comment_id": "c003",
      "text": "有没有检测报告？想看原始证据",
      "like_count": 28,
      "reply_count": 3
    },
    {
      "comment_id": "c004",
      "text": "支持科普，希望多讲点原理",
      "like_count": 9,
      "reply_count": 0
    }
  ],
  "interaction_stats": {
    "play_count": 120000,
    "like_count": 5600,
    "collect_count": 810,
    "share_count": 340,
    "comment_count": 486
  },
  "metadata": {
    "platform": "demo",
    "topic": "health",
    "creator_type": "expert"
  }
}
```

### 10.2 Demo 输出文件

文件：`examples/demo_output.json`

```json
{
  "video_id": "demo_001",
  "backfire_index": 0.37,
  "risk_score": 0.42,
  "risk_level": "medium",
  "category_distribution": {
    "fully_convinced": 0.25,
    "supplementary_agreement": 0.25,
    "neutral_observation": 0.0,
    "reasonable_questioning": 0.25,
    "value_based_rebuttal": 0.0,
    "typical_backfire": 0.25
  },
  "key_findings": [
    "评论区存在一定合理质疑，主要集中在证据来源不足。",
    "部分评论出现对权威辟谣的不信任表达，存在中等逆火风险。",
    "视频需要补充检测报告、数据来源和更清晰的证据链。"
  ],
  "recommendations": [
    "在视频开头加入共情式回应，先承认用户担忧的合理性。",
    "补充原始检测报告、来源链接或权威第三方证据。",
    "减少单纯命令式或权威式表达，改为解释原因和证据路径。",
    "针对高赞质疑评论生成分层回应，提高评论区信任转化率。"
  ]
}
```

---

## 11. Pipeline 设计

文件：`pipelines/demo_pipeline.py`

```python
from pathlib import Path

from backfireindex_agent.agents.data_collector import DataCollectorAgent
from backfireindex_agent.agents.multimodal_understanding import MultimodalUnderstandingAgent
from backfireindex_agent.agents.cognitive_annotation import CognitiveAnnotationAgent
from backfireindex_agent.agents.prediction_explanation import PredictionExplanationAgent
from backfireindex_agent.agents.strategy_generation import StrategyGenerationAgent
from backfireindex_agent.schemas.report import StrategyReport


class DemoPipeline:
    def __init__(self, config: dict | None = None):
        self.config = config or {}
        self.data_collector = DataCollectorAgent(config=self.config.get("data_collector"))
        self.multimodal_understanding = MultimodalUnderstandingAgent(config=self.config.get("multimodal_understanding"))
        self.cognitive_annotation = CognitiveAnnotationAgent(config=self.config.get("cognitive_annotation"))
        self.prediction_explanation = PredictionExplanationAgent(config=self.config.get("prediction_explanation"))
        self.strategy_generation = StrategyGenerationAgent(config=self.config.get("strategy_generation"))

    def run(self, input_path: str | Path) -> StrategyReport:
        sample = self.data_collector.run(input_path)
        feature_set = self.multimodal_understanding.run(sample)
        annotation_result = self.cognitive_annotation.run(sample)
        prediction_result = self.prediction_explanation.run((feature_set, annotation_result))
        report = self.strategy_generation.run((sample, annotation_result, prediction_result))
        return report
```

---

## 12. CLI 与脚本设计

### 12.1 CLI 文件

文件：`src/backfireindex_agent/cli.py`

```python
import argparse
from pathlib import Path

from backfireindex_agent.pipelines.demo_pipeline import DemoPipeline
from backfireindex_agent.utils.io import save_json, save_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run BackfireIndex-Agent demo pipeline.")
    parser.add_argument("--input", required=True, help="Path to demo input JSON file.")
    parser.add_argument("--output-json", default="examples/demo_output.json", help="Path to save output JSON.")
    parser.add_argument("--output-report", default="examples/demo_report.md", help="Path to save markdown report.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    pipeline = DemoPipeline()
    report = pipeline.run(Path(args.input))

    save_json(report.model_dump(), args.output_json)
    save_text(report.markdown_report, args.output_report)

    print("[BackfireIndex-Agent] Demo pipeline completed.")
    print(f"Backfire Index: {report.backfire_index}")
    print(f"Risk Score: {report.risk_score}")
    print(f"Risk Level: {report.risk_level}")
    print(f"Report saved to: {args.output_report}")


if __name__ == "__main__":
    main()
```

### 12.2 Demo 运行脚本

文件：`scripts/run_demo.py`

```python
from backfireindex_agent.cli import main


if __name__ == "__main__":
    main()
```

### 12.3 推荐运行命令

```bash
python scripts/run_demo.py --input examples/demo_input.json
```

预期终端输出：

```text
[Agent 1] Loading and cleaning input data...
[Agent 2] Extracting multimodal features...
[Agent 3] Annotating comment cognition levels...
[Agent 4] Predicting acceptance risk...
[Agent 5] Generating strategy report...

[BackfireIndex-Agent] Demo pipeline completed.
Backfire Index: 0.37
Risk Score: 0.42
Risk Level: medium
Report saved to: examples/demo_report.md
```

---

## 13. 配置文件设计

文件：`configs/default.yaml`

```yaml
project:
  name: BackfireIndex-Agent
  version: 0.1.0
  language: zh

llm:
  provider: mock
  model_name: mock-cognitive-annotator
  temperature: 0.1
  max_retries: 2

risk_thresholds:
  low: 0.35
  high: 0.70

backfire_index:
  weights:
    fully_convinced: 0.0
    supplementary_agreement: 0.1
    neutral_observation: 0.3
    reasonable_questioning: 0.55
    value_based_rebuttal: 0.8
    typical_backfire: 1.0

logging:
  level: INFO
  format: "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
```

文件：`.env.example`

```bash
# Optional: only needed when using real LLM provider
OPENAI_API_KEY=your_api_key_here
ANTHROPIC_API_KEY=your_api_key_here
DEEPSEEK_API_KEY=your_api_key_here
```

注意：真实 `.env` 必须写入 `.gitignore`，不能上传 GitHub。

---

## 14. Prompt 设计

### 14.1 评论认知标注 Prompt

文件：`configs/prompts/cognitive_annotation_prompt.md`

```markdown
你是一个短视频辟谣效果评估助手。请根据视频上下文和用户评论，判断评论体现的认知状态。

## 视频上下文
{video_context}

## 用户评论
{comment_text}

## 可选类别
1. fully_convinced：用户明确表示信服辟谣内容。
2. supplementary_agreement：用户基本认同，并补充相关信息。
3. neutral_observation：用户中立观望，没有明显信服或反驳。
4. reasonable_questioning：用户提出合理质疑，如要求证据、数据来源或解释。
5. value_based_rebuttal：用户基于立场、价值观或身份认同进行反驳。
6. typical_backfire：用户因辟谣内容反而强化对原谣言的相信。

## 输出格式
请只输出 JSON：

{
  "category": "one_of_the_categories_above",
  "confidence": 0.0,
  "rationale": "一句话解释判断原因"
}
```

### 14.2 策略生成 Prompt

文件：`configs/prompts/strategy_generation_prompt.md`

```markdown
你是一个短视频辟谣策略优化助手。请根据以下分析结果，生成可执行的优化建议。

## 视频标题
{video_title}

## 逆火指数
{backfire_index}

## 风险等级
{risk_level}

## 关键归因
{feature_attributions}

## 评论认知分布
{category_distribution}

## 输出要求
请生成：
1. 三条关键发现
2. 四条可执行优化建议
3. 一段适合创作者理解的总结

语言要求：专业、简洁、可操作。
```

---

## 15. README 规划

文件：`README.md`

建议结构如下：

```markdown
# BackfireIndex-Agent

An agentic multimodal evaluation system for predicting whether short-video debunking content will be accepted by audiences.

## Why This Project

Most debunking systems focus on detecting rumors or measuring popularity. However, high exposure does not guarantee audience acceptance. BackfireIndex-Agent predicts whether a debunking video may trigger skepticism or backfire effects.

## Core Features

- Multimodal short-video feature extraction
- LLM-based cognitive annotation for comments
- Backfire Index calculation
- Debunking effectiveness prediction
- Explainable risk attribution
- Strategy generation for content optimization

## Workflow

![Workflow](assets/workflow.png)

## Project Structure

```text
src/backfireindex_agent/
├── agents/
├── schemas/
├── metrics/
├── models/
├── pipelines/
└── utils/
```

## Quick Start

```bash
git clone https://github.com/<your-username>/backfireindex-agent.git
cd backfireindex-agent
pip install -r requirements.txt
python scripts/run_demo.py --input examples/demo_input.json
```

## Demo Output

```text
Backfire Index: 0.37
Risk Score: 0.42
Risk Level: medium
```

## Example Report

See `examples/demo_report.md`.

## Roadmap

- [x] Demo pipeline
- [x] Backfire Index calculation
- [x] Mock LLM annotation
- [ ] Real LLM provider integration
- [ ] ASR / OCR integration
- [ ] Multimodal embedding model
- [ ] Web dashboard

## License

MIT
```

---

## 16. 依赖设计

### 16.1 `requirements.txt`

```txt
pydantic>=2.0.0
pyyaml>=6.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
rich>=13.0.0
python-dotenv>=1.0.0
pytest>=7.0.0
```

### 16.2 可选依赖

后续版本可以加入：

```txt
openai
anthropic
opencv-python
pillow
librosa
transformers
torch
sentence-transformers
```

Demo 初期不建议引入过多重依赖，否则别人很难跑起来。

---

## 17. 测试规划

### 17.1 测试目标

测试不追求覆盖所有 AI 行为，而是保证核心数据结构和流程稳定。

### 17.2 测试文件

#### `tests/test_backfire_index.py`

测试内容：

- 空评论列表返回 0.0
- 全部信服评论返回低逆火指数
- 全部典型逆火评论返回高逆火指数
- 混合评论能返回 0 到 1 之间的值

#### `tests/test_schemas.py`

测试内容：

- `DebunkingVideoSample` 能正确解析 demo JSON
- `CognitiveAnnotationResult` 的枚举值合法
- `StrategyReport` 能导出为 JSON

#### `tests/test_demo_pipeline.py`

测试内容：

- Pipeline 能完整跑通
- 输出包含 `backfire_index`
- 输出包含 `risk_level`
- 输出包含至少一条 `recommendations`

---

## 18. GitHub 提交规划

### 18.1 第一次提交

```bash
git add .
git commit -m "Initial project scaffold for BackfireIndex-Agent"
```

内容包括：

- 目录结构
- README
- requirements
- demo input/output
- 核心 schema
- 基础 Agent 类

### 18.2 第二次提交

```bash
git commit -m "Implement demo pipeline and backfire index calculation"
```

内容包括：

- `calculate_backfire_index()`
- `DemoPipeline`
- `run_demo.py`
- 初步测试

### 18.3 第三次提交

```bash
git commit -m "Add cognitive annotation and strategy generation mock agents"
```

内容包括：

- mock LLM 标注逻辑
- 策略生成逻辑
- demo report 生成

---

## 19. `.gitignore` 规划

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd

# Virtual environments
.venv/
venv/
env/

# Secrets
.env
.env.*
*.key
*.pem
credentials.*
secrets.*

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Data and media
data/raw/
data/private/
datasets/
*.mp4
*.mov
*.avi
*.mkv
*.webm

# Models
models/checkpoints/
*.pt
*.pth
*.ckpt
*.safetensors
*.onnx
*.pkl
*.joblib

# Cache and outputs
cache/
tmp/
outputs/
.ipynb_checkpoints/
```

---

## 20. 后续扩展路线

### V0.1：GitHub Demo 版本

目标：让审核者或开发者 3 分钟内看懂项目，1 条命令跑通 Demo。

功能：

- Demo JSON 输入
- Mock 多模态特征提取
- Mock LLM 评论认知标注
- 逆火指数计算
- 风险等级预测
- Markdown 报告输出

### V0.2：真实 LLM 接入版本

目标：支持 GPT / Claude / DeepSeek / MiMo 等模型进行真实评论标注。

功能：

- LLM Provider 抽象
- Prompt 模板管理
- JSON Schema 校验
- 自一致性标注
- 批量评论处理

### V0.3：真实多模态处理版本

目标：处理真实短视频文件。

功能：

- ASR 转写
- OCR 字幕提取
- 关键帧抽取
- 视觉特征识别
- 音频韵律分析

### V0.4：建模与解释版本

目标：训练真实辟谣有效性预测模型。

功能：

- 特征融合
- MLP / LightGBM / Logistic Regression 对比
- SHAP 或特征重要性解释
- 模型评估报告

### V0.5：产品化展示版本

目标：做成可演示 Web App。

功能：

- Streamlit / Gradio 前端
- 上传视频或 JSON
- 展示逆火指数仪表盘
- 展示评论认知分布
- 输出策略报告

---

## 21. 最小可行版本实现优先级

如果从 0 开始写代码，建议优先级如下：

1. 创建目录结构和 README
2. 写 `schemas/` 数据结构
3. 写 `metrics/backfire_index.py`
4. 写 `DataCollectorAgent`
5. 写 `CognitiveAnnotationAgent` 的 mock 版本
6. 写 `PredictionExplanationAgent` 的规则版本
7. 写 `StrategyGenerationAgent`
8. 写 `DemoPipeline`
9. 写 `scripts/run_demo.py`
10. 写 `examples/demo_report.md`
11. 写测试
12. 上传 GitHub

---

## 22. 项目一句话介绍

中文：

> BackfireIndex-Agent 是一个面向短视频辟谣内容的多模态 Agent 系统，用于预测辟谣信息是否真正被用户接受，并生成可解释的发布前优化策略。

英文：

> BackfireIndex-Agent is an agentic multimodal evaluation system for predicting audience acceptance and backfire risk in short-video debunking content.

---

## 23. 项目展示重点

GitHub 页面和申请材料中应突出以下内容：

1. 不是普通谣言检测，而是辟谣有效性预测。
2. 不是单点调用 LLM，而是多 Agent 工作流。
3. 不是只输出分类结果，而是输出逆火指数、风险等级、归因解释和策略建议。
4. 不是纯论文概念，而是有 Demo 输入、Demo 输出、运行脚本和报告文件。
5. 不上传真实敏感数据，只展示脱敏样例与可复现流程。

---

## 24. 开发注意事项

1. 不要将真实 API Key、Cookie、账单截图、原始爬虫数据上传 GitHub。
2. Demo 数据必须脱敏或模拟。
3. README 中应说明当前项目是 prototype，不要夸张声称已大规模商用。
4. 代码要保证一条命令可以跑通 Demo。
5. 所有输出尽量结构化，方便截图展示和后续扩展。

---

## 25. 最终目标

这个项目的最终展示形态应当是：

```text
一个 GitHub 仓库
  ├── README 能清楚说明项目价值
  ├── workflow.png 能展示技术架构
  ├── examples/demo_input.json 能展示输入
  ├── examples/demo_output.json 能展示输出
  ├── examples/demo_report.md 能展示分析报告
  ├── scripts/run_demo.py 能一键运行
  └── src/backfireindex_agent/ 能体现工程结构
```

这样即使审核者不运行代码，也能通过 README、流程图、Demo 输出和项目结构快速判断：这是一个具备真实 AI Agent 设计能力的项目，而不是一个简单脚本。

