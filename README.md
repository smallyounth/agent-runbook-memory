# Agent Runbook Memory：长期智能体记忆最小可行性验证

本项目面向中文 AI 学习者，用本地代码验证论文 **LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues** 中的一个核心方法论：把智能体的长期交互轨迹沉淀为结构化的 `AgentRunbook-R` 记忆，再用于后续任务问答。

这不是完整复现论文，而是验证一个工程问题：

> 当智能体历史轨迹很长时，把原始轨迹压缩成结构化 runbook 记忆池，是否比只看最近若干条日志更容易回答长期记忆问题？

## 论文信息

- 论文标题：LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues
- arXiv：https://arxiv.org/abs/2605.12493
- 提交日期：2026-05-12
- 方向：长期智能体记忆、agent memory、经验沉淀、记忆评测

## 本项目验证什么

项目构造了一个小型 agent 工作轨迹：包括客户偏好、工具坑点、失败经验、成功流程和历史决策。

实验比较两种记忆策略：

- `last_k_memory`：只读取最近 K 条原始日志。
- `runbook_memory`：从完整轨迹中抽取结构化记忆条目，再按问题检索相关经验。

## 如何运行

```powershell
cd D:\codex\github\ai-paper-agent-runbook-memory
python experiments\run.py
```

运行测试：

```powershell
cd D:\codex\github\ai-paper-agent-runbook-memory
python -m unittest discover -s tests -p "test_*.py"
```

## 当前结果

运行后会生成：

```text
experiments/outputs/results.json
experiments/outputs/results.md
```

预期现象：`runbook_memory` 能回答跨时间、跨事件的长期记忆问题，而 `last_k_memory` 对早期经验和抽象流程记忆更容易失败。

## 结论

结论：**有条件可行**。

本地实验支持论文的局部工程直觉：长期 agent 记忆不应只依赖原始上下文窗口；把轨迹整理为结构化 runbook，可以提高后续任务中经验复用的可检索性。

