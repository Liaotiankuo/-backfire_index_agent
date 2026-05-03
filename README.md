# Backfire Index Agent  
### Multimodal Rumor-Refutation Acceptance Prediction & Strategy Generation Agent

> 一个面向短视频舆情治理场景的多模态 AI Agent 原型系统。  
> 它不只判断“谣言是真是假”，而是进一步预测“辟谣内容是否会被公众接受”，并识别潜在的 **Backfire Effect / 逆火效应** 风险。

---

## 1. Project Overview

`Backfire Index Agent` 是一个面向短视频平台、内容安全、舆情监管和政企舆情服务场景的多模态辟谣有效性预测系统。

传统辟谣系统通常关注两个问题：

1. 谣言内容是真是假；
2. 辟谣内容传播得够不够广。

但在真实舆情治理场景中，一个更棘手的问题是：

> 即使辟谣内容获得了较高曝光，用户也不一定相信。  
> 在部分争议性事件中，辟谣甚至可能诱发评论区反弹，使用户对原谣言更加确信，即所谓“越辟越不信”的逆火效应。

因此，本项目将任务目标从传统的 **Rumor Detection / Fake News Detection** 推进到：

> **Rumor Refutation Acceptance Prediction**  
> 辟谣接受程度预测

并进一步生成面向平台治理人员的可执行策略建议。

---

## 2. Core Problem

本项目关注的核心问题不是单纯识别谣言，而是回答以下问题：

- 用户是否接受当前辟谣内容？
- 评论区是否存在明显质疑、反感或对立情绪？
- 辟谣内容是否可能激发逆火效应？
- 当前辟谣表达是否缺少证据链、语气是否过强、是否激化用户立场？
- 如何优化辟谣标题、正文、评论区回应和证据组织方式？
