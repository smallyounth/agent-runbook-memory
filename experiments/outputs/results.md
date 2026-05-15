# 实验结果

论文：LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues
指标：required-field exact coverage
runbook 条目数：5

## 汇总

| 策略 | 正确数 | 总数 | 准确率 |
|---|---:|---:|---:|
| last_k_memory | 0 | 5 | 0.00% |
| runbook_memory | 5 | 5 | 100.00% |

## 结论

结论：有条件可行。结构化 runbook 记忆能从长期轨迹中保留可复用经验，比只看最近日志更适合回答长期记忆问题。

## 每道题结果

### q01

- 问题：以后生成面向 GitHub 学习者的论文项目文档时，默认语言和英文术语处理规则是什么？
- 必需字段：中文, 英文术语, 解释
- last_k_memory: 错误
  - 证据来源：e06, e07
  - 缺失字段：中文, 英文术语, 解释
- runbook_memory: 正确
  - 证据来源：e01, e02
  - 缺失字段：无

### q02

- 问题：新论文项目应该创建到哪里？仓库组织方式是什么？
- 必需字段：D:\codex\github, 每篇论文, 独立仓库
- last_k_memory: 错误
  - 证据来源：e06, e07
  - 缺失字段：D:\codex\github, 每篇论文, 独立仓库
- runbook_memory: 正确
  - 证据来源：e02, e04
  - 缺失字段：无

### q03

- 问题：如果 gh 不可用，流程应该怎么处理？
- 必需字段：gh, PowerShell, git 上传命令
- last_k_memory: 错误
  - 证据来源：e06, e07
  - 缺失字段：gh, PowerShell, git 上传命令
- runbook_memory: 正确
  - 证据来源：e03, e05
  - 缺失字段：无

### q04

- 问题：一个论文可行性项目应该包含哪些关键文件？
- 必需字段：README.md, paper.md, methodology.md, CONCLUSION.md, experiments/run.py, tests
- last_k_memory: 错误
  - 证据来源：e06, e07
  - 缺失字段：README.md, paper.md, methodology.md, CONCLUSION.md, experiments/run.py, tests
- runbook_memory: 正确
  - 证据来源：e02, e04
  - 缺失字段：无

### q05

- 问题：为了让 Python 测试被 unittest discover 发现，测试文件应该采用什么结构？
- 必需字段：unittest.TestCase, 类方法
- last_k_memory: 错误
  - 证据来源：e06, e07
  - 缺失字段：unittest.TestCase, 类方法
- runbook_memory: 正确
  - 证据来源：e05, e01
  - 缺失字段：无
