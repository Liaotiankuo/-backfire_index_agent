# Backfire Index Agent

## 多模态辟谣有效性评估与逆火风险预测 Agent

`Backfire Index Agent` 是一个面向短视频舆情治理场景的多模态 AI Agent 原型系统。

本项目关注的核心问题不是简单判断“谣言是真是假”，而是进一步评估：

> 辟谣视频发布后，评论区用户是否真正接受了辟谣信息？

在真实舆情治理中，辟谣内容即使获得较高曝光，也不一定能真正说服用户。部分辟谣视频甚至可能在评论区引发反弹，使用户对原谣言更加确信，形成“越辟越不信”的逆火效应。

因此，本项目将任务目标从传统的 `Rumor Detection` 推进到：

> **Rumor Refutation Effectiveness Evaluation**  
> 辟谣有效性评估

系统通过多模态 Agent 对辟谣视频进行信息提取，并逐条分析评论区用户对辟谣内容的接受程度，最终计算 `Backfire Index`，用于衡量当前辟谣视频可能引发逆火效应的风险。

---

## 1. 项目核心思想

传统辟谣系统通常关注以下指标：

- 谣言真假；
- 视频播放量；
- 点赞量；
- 评论量；
- 转发量；
- 基础情感倾向。

但这些指标无法直接回答一个更关键的问题：

> 用户是否真正接受了辟谣？

一个辟谣视频可能播放量很高，点赞量也不低，但评论区大量用户仍然不相信辟谣内容，甚至认为辟谣是在“掩盖真相”“洗白”“转移视线”。这种情况下，辟谣虽然完成了传播，却没有完成说服。

因此，本项目将评论区对辟谣视频的接受程度作为核心评估对象。

项目的基本判断逻辑是：

```text
辟谣是否有效，不只取决于辟谣内容是否正确，
更取决于评论区用户是否接受该辟谣内容。
```

---

## 2. Backfire Index 指标

本项目构建了一个用于衡量辟谣逆火风险的核心指标：

> Backfire Index

该指标基于评论区用户对辟谣内容的接受程度计算。

简单来说，系统会对每条评论判断两件事：

1. 这条评论是否接受辟谣；
2. 这条评论在评论区中的影响力有多大。

然后根据每条评论的标注结果和权重，计算当前辟谣视频的整体逆火风险。

---

## 3. Backfire Index 计算方式

Backfire Index 的计算方式可以表示为：

```text
Backfire Index = 所有评论的加权逆火得分之和 / 所有评论权重之和 × 100
```

其中：

```text
每条评论的加权逆火得分 = 评论权重 × 逆火标签
```

变量说明：

| 变量 | 含义 |
|---|---|
| n | 当前辟谣视频下被分析的评论总数 |
| i | 第 i 条评论 |
| l_i | 第 i 条评论的 0/1 标注结果 |
| w_i | 第 i 条评论的权重 |
| Backfire Index | 当前辟谣视频的逆火风险指数 |

其中：

```text
l_i = 0：表示该评论接受辟谣，或未表现出明显逆火倾向
l_i = 1：表示该评论不接受辟谣，或存在逆火倾向
```

因此，Backfire Index 的直观含义是：

```text
在考虑评论影响力权重后，评论区中“不接受辟谣 / 出现逆火倾向”的比例。
```

Backfire Index 越高，说明评论区越不接受当前辟谣内容，辟谣视频越可能引发逆火效应。

Backfire Index 越低，说明评论区对辟谣内容的接受程度越高，辟谣效果越稳定。

---

## 4. 指标解释

Backfire Index 的取值范围为：

```text
0 - 100
```

参考解释如下：

| Backfire Index | 含义 |
|---:|---|
| 0 - 20 | 评论区基本接受辟谣，逆火风险较低 |
| 20 - 40 | 存在少量质疑，需要关注评论区反馈 |
| 40 - 60 | 接受程度不稳定，存在明显争议 |
| 60 - 80 | 大量评论不接受辟谣，逆火风险较高 |
| 80 - 100 | 评论区明显反向解读，辟谣可能失败 |

---

## 5. 评论 0/1 标注规则

系统会对每条评论进行 0/1 标注。

### 5.1 标注为 0 的情况

当评论表现为以下情况时，标注为：

```text
l_i = 0
```

表示该评论接受辟谣，或至少没有表现出明显逆火倾向。

典型情况包括：

- 用户明确相信辟谣内容；
- 用户认可视频中的证据；
- 用户表示原谣言不可信；
- 用户态度从怀疑转向中立或接受；
- 评论没有继续强化原谣言；
- 评论没有对辟谣内容进行反向解读。

示例：

```text
“这个解释比较清楚，之前确实被误导了。”
```

```text
“看完证据之后感觉原视频说法不太靠谱。”
```

---

### 5.2 标注为 1 的情况

当评论表现为以下情况时，标注为：

```text
l_i = 1
```

表示该评论不接受辟谣，或存在逆火倾向。

典型情况包括：

- 用户明确不相信辟谣内容；
- 用户继续支持原谣言；
- 用户认为辟谣是在“洗地”；
- 用户认为平台或官方在压制信息；
- 用户对辟谣证据进行反向解读；
- 用户在评论区二次传播原谣言；
- 用户表达强烈质疑、讽刺、抵触或阴谋论式解释。

示例：

```text
“越解释越像真的有问题。”
```

```text
“这种辟谣一看就是在洗。”
```

```text
“如果是假的，为什么现在才出来解释？”
```

---

## 6. 评论权重设计

为了避免所有评论被简单等权处理，系统会为每条评论计算权重 `w_i`。

评论权重综合考虑以下因素：

- 点赞数；
- 回复数；
- 评论发布时间；
- 情绪强度；
- 评论语义代表性；
- 是否位于高互动讨论链；
- 是否代表评论区高频质疑点；
- 是否对其他用户产生二次影响。

权重的作用是让高影响力评论在 Backfire Index 中占据更合理的位置。

例如，一条高赞且引发大量回复的质疑评论，比一条无人互动的普通评论更能代表评论区的实际接受状态。

权重函数可以简单理解为：

```text
w_i = f(点赞数, 回复数, 情绪强度, 语义代表性, 讨论位置, 时间衰减)
```

---

## 7. Agent 工作流

本项目采用多 Agent 协作流程，而不是单次大模型问答。

整体流程如下：

```text
短视频输入
    ↓
视频辟谣信息提取 Agent
    ↓
知识库检索 Agent
    ↓
评论语义比对 Agent
    ↓
评论 0/1 标注 Agent
    ↓
评论权重计算 Agent
    ↓
Backfire Index 计算 Agent
    ↓
策略生成 Agent
    ↓
人工复核 / 舆情治理决策
```

---

## 8. 视频辟谣信息提取 Agent

`视频辟谣信息提取 Agent` 负责从辟谣视频中提取核心辟谣信息。

输入内容包括：

- 视频标题；
- 视频文案；
- ASR 语音转写；
- OCR 屏幕文字；
- 视频关键帧信息；
- 视频中的事实声明；
- 视频中的证据链；
- 视频试图反驳的原谣言对象。

该 Agent 会将非结构化视频内容转化为结构化辟谣信息。

输出示例：

```json
{
  "rumor_claim": "原谣言声称某公共事件存在人为隐瞒",
  "refutation_claim": "辟谣视频指出该说法缺乏证据，并给出时间线说明",
  "evidence_chain": [
    "官方通报",
    "现场时间线",
    "第三方媒体核验",
    "视频画面 OCR 信息"
  ],
  "refutation_focus": [
    "事实纠正",
    "时间线澄清",
    "证据补充"
  ]
}
```

---

## 9. 知识库检索 Agent

`知识库检索 Agent` 负责检索和整理与当前辟谣视频相关的背景知识。

知识库内容包括：

- 权威事实来源；
- 原始事件背景；
- 原谣言主张；
- 辟谣材料；
- 历史相似案例；
- 平台治理经验；
- 领域知识；
- 事件时间线。

该 Agent 的作用是避免模型只根据评论表面情绪进行判断，而是结合事实背景和辟谣证据，对评论是否接受辟谣进行更准确的语义判定。

---

## 10. 评论语义比对 Agent

`评论语义比对 Agent` 负责逐条分析评论与辟谣信息之间的语义关系。

它会判断每条评论属于以下哪类：

- 接受辟谣；
- 部分接受辟谣；
- 中立观望；
- 质疑辟谣；
- 支持原谣言；
- 反向解读辟谣；
- 阴谋论式再解释；
- 情绪化抵触；
- 要求补充证据；
- 与辟谣主题无关。

该 Agent 的核心任务是判断评论是否真正接受了视频中的辟谣信息，而不是只做简单情感分类。

例如：

```text
“这个说法听起来还是有问题。”
```

这类评论情绪未必强烈，但语义上并没有接受辟谣内容，因此可能被判断为质疑辟谣。

再如：

```text
“说这么多不就是想洗白吗？”
```

这类评论不仅不接受辟谣，还对辟谣行为本身进行反向解读，因此属于明显逆火倾向。

---

## 11. 评论 0/1 标注 Agent

`评论 0/1 标注 Agent` 会结合以下信息，对每条评论进行标注：

- 辟谣视频提取结果；
- 原谣言主张；
- 知识库检索结果；
- 当前评论语义；
- 评论与辟谣证据之间的对应关系；
- 评论是否继续强化原谣言；
- 评论是否对辟谣进行反向解读。

标注规则如下：

```text
l_i = 0：接受辟谣，或未表现明显逆火倾向
l_i = 1：不接受辟谣，或存在逆火倾向
```

输出示例：

```json
{
  "comment_id": "c_001",
  "comment_text": "越解释越像真的有问题",
  "semantic_relation": "反向解读辟谣内容",
  "label": 1,
  "reason": "评论未接受辟谣，且将辟谣行为解释为问题存在的证据"
}
```

```json
{
  "comment_id": "c_002",
  "comment_text": "这个时间线讲清楚了，之前确实误会了",
  "semantic_relation": "接受辟谣内容",
  "label": 0,
  "reason": "评论明确表示接受视频中的时间线解释"
}
```

---

## 12. 评论权重计算 Agent

`评论权重计算 Agent` 会为每条评论生成权重 `w_i`。

权重计算考虑：

```text
w_i = f(likes, replies, emotion_intensity, semantic_representativeness, discussion_position, time_decay)
```

其中：

- `likes` 表示评论点赞数；
- `replies` 表示评论回复数；
- `emotion_intensity` 表示情绪强度；
- `semantic_representativeness` 表示该评论是否代表高频观点；
- `discussion_position` 表示该评论是否处于关键讨论链；
- `time_decay` 表示评论发布时间对当前舆情判断的影响。

该模块的目标是让 Backfire Index 更接近真实评论区影响力结构，而不是简单统计正负评论数量。

---

## 13. Backfire Index 计算 Agent

`Backfire Index 计算 Agent` 会基于每条评论的标签和权重，计算当前辟谣视频的整体逆火风险。

计算逻辑如下：

```text
第 1 步：判断每条评论是否接受辟谣，得到 0/1 标签
第 2 步：计算每条评论的影响力权重
第 3 步：计算每条评论的“权重 × 逆火标签”
第 4 步：将所有评论的加权逆火得分相加
第 5 步：除以所有评论权重之和
第 6 步：乘以 100，得到 Backfire Index
```

计算示例：

```text
评论总数：200 条
存在逆火倾向的评论：64 条
加权后逆火评论权重占比：0.37

Backfire Index = 37
```

这说明该辟谣视频并非完全失败，但评论区已经存在明显质疑，需要进一步优化辟谣策略。

---

## 14. 策略生成 Agent

在计算 Backfire Index 后，`策略生成 Agent` 会根据评论区的具体质疑点生成优化建议。

策略包括：

- 补充证据链；
- 调整辟谣标题；
- 优化辟谣语气；
- 降低对立性表达；
- 回应高频质疑点；
- 优先处理高影响力质疑评论；
- 增加权威来源解释；
- 将结论式辟谣改为证据式说明；
- 针对评论区误解生成二次回应内容。

输出示例：

```json
{
  "backfire_index": 37,
  "risk_level": "medium",
  "main_resistance_points": [
    "用户认为证据链不完整",
    "部分高赞评论质疑视频回避核心问题",
    "评论区存在将辟谣解释为洗白的倾向"
  ],
  "strategy_suggestions": [
    "补充原始事件时间线",
    "在标题中突出事实核验依据",
    "优先回应高频质疑评论",
    "减少压制式表达，改用解释型表达",
    "增加第三方权威来源链接"
  ]
}
```

---

## 15. 实验结果

在原型实验中，本项目将基于 Backfire Index 的 Agent 方法与传统方法进行了对比。

传统基线方法主要依赖：

- 播放量；
- 点赞量；
- 评论量；
- 转发量；
- 基础情感分析；
- 简单传播热度特征。

本项目方法引入：

- 辟谣信息抽取；
- 评论语义比对；
- 知识库辅助判断；
- 评论 0/1 标注；
- 评论权重建模；
- Backfire Index 计算；
- Agent 策略生成。

实验结果如下：

| Method | Accuracy | F1 Score | Backfire Recall |
|---|---:|---:|---:|
| Propagation Features + Sentiment Baseline | 72.4% | 0.711 | 68.3% |
| Multimodal Feature Model | 78.6% | 0.774 | 74.9% |
| Backfire Index Agent | **84.1%** | **0.823** | **81.6%** |

---

## 16. Token 消耗

以一条约 1 分钟短视频为例，系统通常处理：

- 视频标题；
- 视频文案；
- ASR 语音转写；
- OCR 文本；
- 关键帧信息；
- 原谣言主张；
- 辟谣证据链；
- 约 150—300 条评论；
- 知识库检索结果；
- 评论语义标注；
- Backfire Index 计算；
- 策略生成。

平均 Token 消耗约为：

```text
Input Tokens: 约 21,000
Output Tokens: 约 7,000
Total Tokens: 约 28,000 / video
```

系统通过评论聚类、分层摘要和 Agent 闭环推理，在控制 Token 成本的同时，尽可能保留评论区主要质疑点、立场变化和高影响力评论信息。

---

## 17. 应用场景

本项目可用于：

- 短视频平台内容安全治理；
- 政企舆情监管；
- 辟谣内容效果评估；
- 评论区风险识别；
- 公共事件回应策略优化；
- 内容审核辅助决策；
- 舆情公司报告生成；
- 平台治理策略推荐。

目前，该项目已在 2 家舆情监管 / 内容安全相关公司进行小规模 POC 验证，用于辅助判断辟谣内容是否被评论区接受，并识别潜在逆火风险。

---

## 18. 研究背景

本项目相关研究方向已获得国家自然科学基金支持，研究内容聚焦于：

- 网络谣言治理；
- 辟谣接受机制；
- 评论区语义分析；
- 多模态舆情理解；
- 逆火效应预测；
- AI Agent 辅助社会治理。

---

## 19. Repository Structure

```text
backfire_index_agent/
│
├── agents/
│   ├── video_refutation_extraction_agent.py
│   ├── knowledge_base_retrieval_agent.py
│   ├── comment_semantic_matching_agent.py
│   ├── comment_labeling_agent.py
│   ├── comment_weighting_agent.py
│   ├── backfire_index_agent.py
│   └── strategy_generation_agent.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── demo_cases/
│
├── knowledge_base/
│   ├── rumor_claims/
│   ├── refutation_evidence/
│   └── event_timelines/
│
├── models/
│   ├── feature_extractor.py
│   ├── label_predictor.py
│   └── backfire_index.py
│
├── prompts/
│   ├── refutation_extraction_prompt.md
│   ├── semantic_matching_prompt.md
│   ├── comment_labeling_prompt.md
│   ├── weighting_prompt.md
│   └── strategy_generation_prompt.md
│
├── outputs/
│   ├── demo_result.json
│   ├── backfire_report.md
│   └── strategy_report.md
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 20. Quick Start

```bash
git clone https://github.com/Liaotiankuo/-backfire_index_agent.git

cd -backfire_index_agent

pip install -r requirements.txt

python app.py
```

---

## 21. Example Output

```json
{
  "video_id": "demo_001",
  "rumor_claim": "原谣言声称某公共事件存在人为隐瞒",
  "refutation_claim": "辟谣视频通过时间线和权威来源进行澄清",
  "comment_analysis": {
    "total_comments": 200,
    "labeled_as_accepted": 136,
    "labeled_as_backfire": 64
  },
  "weighted_result": {
    "weighted_backfire_ratio": 0.37,
    "backfire_index": 37
  },
  "risk_level": "medium",
  "main_resistance_points": [
    "证据链不够完整",
    "高赞评论质疑辟谣回避核心问题",
    "部分用户将辟谣行为反向解释为洗白"
  ],
  "strategy_suggestions": [
    "补充权威来源和原始证据",
    "优化标题，突出事实核验依据",
    "优先回应高互动质疑评论",
    "降低对立式表达",
    "将结论式辟谣改为证据链式说明"
  ]
}
```

---

## 22. 项目价值

在真实舆情治理中，辟谣的目标不是简单地发布一个“正确答案”，而是让公众理解、接受并停止传播错误信息。

如果评论区大量用户不接受辟谣，甚至将辟谣行为本身解释为“掩盖问题”，那么该辟谣内容就可能产生逆火效应。

`Backfire Index Agent` 的核心价值在于：

```text
从“判断谣言真假”
转向“评估辟谣是否被接受”
再进一步“生成可执行的辟谣优化策略”
```

---

## 23. Disclaimer

This project is a research-oriented prototype for multimodal public opinion analysis and rumor-refutation effectiveness evaluation.

It is designed to support human analysts, content safety teams, and public opinion governance workflows.

The system does not replace human judgment. All public demonstrations should use desensitized data.
