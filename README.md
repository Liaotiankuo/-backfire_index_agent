# BackfireIndex-Agent

BackfireIndex-Agent 是一套面向短视频辟谣内容的智能分析原型系统，专注于“接受风险评估”与“逆火指数预测”。
本项目以清晰的 Agent 工作流为核心，帮助内容团队在发布前快速判断辟谣信息的传播风险与优化方向。

## 核心价值

- 以“受众接受度”为评估目标，而不仅仅关注播放量和互动数据
- 结合文本语义与评论认知特征，构建可解释的风险预测结果
- 生成可落地的优化建议，支持内容发布前的策略迭代
- 以模块化设计为基础，具有良好的扩展性与演示性

## 功能亮点

- 输入结构化短视频样例数据，自动完成分析流水线
- 提取多模态特征并构建解释性向量表示
- 对评论态度进行认知标签估算，生成逆火指数
- 输出风险评分与风险等级，提供趋势归因和策略建议
- 支持 Markdown 格式报告展示，便于汇报和展示

## 演示说明

当前版本已实现一套完整的 Demo 流水线：

1. 读取 `examples/demo_input.json` 中的样例内容
2. 解析文本与评论信息，构建内部特征结构
3. 生成预测结果与策略报告
4. 保存 `examples/demo_output.json`
5. 在终端打印高可读 Markdown 报告

## 运行方式

在项目根目录下执行：

```powershell
.\.venv\Scripts\python.exe scripts\run_demo.py
```

如果还未安装依赖：

```powershell
cd d:\Backfire_Index_Agent
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 输入与输出

### 输入示例

`examples/demo_input.json` 包含：
- 视频基本信息（`video_id`、`video_title`、`video_url`、`cover_url`）
- 文本内容（`asr_text`、`ocr_text`、`caption_text`、`description`）
- 评论列表与互动数据（`comments`、`interaction_stats`）
- 扩展元数据（`metadata`）

### 输出示例

`examples/demo_output.json` 包含：
- `video_id`
- `title`
- `risk_score`
- `risk_level`
- `backfire_index`
- `key_findings`
- `recommendations`

同时控制台会输出用于展示的 Markdown 格式报告。

## 项目架构

- `src/backfireindex_agent/agents/`：Agent 级别模块实现
- `src/backfireindex_agent/schemas/`：数据结构与模型定义
- `src/backfireindex_agent/pipelines/`：演示流水线入口
- `scripts/run_demo.py`：演示启动脚本
- `examples/`：输入与输出样例

## 专业优势

- 使用 `pydantic` 保证输入输出格式一致、结构清晰
- Agent 化设计便于后续接入更多智能组件
- 结果输出兼顾可读性和业务说明性
- 可快速展示“预测 + 分析 + 建议”的闭环样例

## 适用场景

- 内容审核与辟谣决策支持演示
- 短视频团队的策略评估原型验证
- 展示 AI 赋能内容风险判断的技术方案

## 进一步扩展方向

该项目已经搭建起可验证的分析框架，为后续接入音视频理解、真实认知标注和模型训练奠定了稳健基础。
