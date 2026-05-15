# LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues

- 论文地址：https://arxiv.org/abs/2605.12493
- PDF：https://arxiv.org/pdf/2605.12493
- 日期：2026-05-12
- 任务/方向：长期智能体记忆、agent memory、记忆评测、经验复用

## 摘要理解

论文关注长期智能体记忆评测。传统长上下文或简单 RAG 只能“找回材料”，但 experienced colleague 类型的智能体还需要记住长期工作中的偏好、踩坑、策略、流程和环境变化。

论文提出 LongMemEval-V2，并讨论 AgentRunbook-R / AgentRunbook-C 等方法，用结构化 runbook 的方式管理长期记忆。

## 本项目要验证的论文主张

本项目验证以下局部主张：

> 将 agent 历史轨迹沉淀为结构化 runbook 记忆池，可以帮助系统回答跨时间、跨事件、跨经验的问题。

## 为什么选择这篇论文

- 论文提交日期是 2026-05-12，紧贴当前前沿；
- 方法论与 agent 工程高度相关；
- 不需要训练模型即可做最小可行性验证；
- 可以用小型合成轨迹构造可复现实验。

## 本项目不做什么

- 不复现 LongMemEval-V2 完整 benchmark；
- 不调用 LLM 生成记忆；
- 不证明真实生产 agent 记忆系统的泛化效果；
- 不比较所有长期记忆系统。

