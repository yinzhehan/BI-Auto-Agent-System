
# Enterprise BI Auto-Agent System

## 🚀 项目简介
本项目是一个基于大模型（LLM）驱动的**企业级自动化数据洞察与 BI 生成 Agent 系统**。它旨在解决业务人员与数据库之间的“语言隔阂”，通过多 Agent 协作流，实现从自然语言需求到商业洞察报告的自动化闭环。

## 💡 核心痛点解决
- **响应慢**：无需等待数据分析师排期，秒级生成报表。
- **门槛高**：非技术人员通过自然语言即可完成复杂的 SQL 查询。
- **易出错**：内置自主纠错 Agent，利用长链推理修复 SQL 语法错误，保证数据准确性。

## 🛠️ 技术架构 (Multi-Agent Workflow)
1. **Intent-to-SQL Agent**: 负责 schema 感知的意图解析与 SQL 翻译。
2. **Execution & Correction Agent**: 负责 SQL 执行监控。若发生执行错误，Agent 会捕获 Traceback 并结合 Context 进行自主修复。
3. **Insight & BI Agent**: 负责对查询结果进行二次分析，生成结构化的商业建议和可视化代码。

## 📦 快速开始
1. 安装依赖：`pip install -r requirements.txt`
2. 运行 Demo：`python main.py`

## 📈 未来规划
- 集成 RAG 增强对私有业务术语的理解。
- 支持 Echarts 动态图表的前端实时渲染。
