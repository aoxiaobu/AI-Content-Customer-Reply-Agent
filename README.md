# AI Content & Customer Reply Agent

一个用于 **内容生成、客户沟通回复、资料整理** 的轻量级 Agent 自动化项目。  
适合用于展示：你如何使用 Agent / AI 把重复性工作拆解为“意图识别 → 任务执行 → 质量检查 → 最终输出 → 日志记录”的自动化流程。

> 说明：本项目默认使用本地模拟 LLM，方便直接运行演示；如果你有自己的大模型 API，也可以在 `llm_client.py` 中接入真实模型服务。

---

## 项目解决的核心痛点

日常工作中，经常需要重复处理以下任务：

- 根据产品/服务信息生成小红书、公众号、短视频脚本等内容；
- 回复客户关于价格、流程、售后、预约等重复问题；
- 将杂乱资料整理成结构化摘要或方案初稿；
- 反复修改语气、格式和表达，耗费大量人工时间。

本项目通过多 Agent 协作，把这些工作流程自动化，减少人工重复操作，提高输出稳定性。

---

## 核心逻辑流

```mermaid
flowchart LR
    A[用户输入需求] --> B[IntentAgent 意图识别]
    B --> C{任务类型}
    C -->|内容生成| D[ContentAgent 生成内容]
    C -->|客户回复| E[CustomerReplyAgent 生成回复]
    C -->|资料整理| F[SummaryAgent 结构化总结]
    D --> G[QualityAgent 质量检查]
    E --> G
    F --> G
    G --> H[FinalAgent 汇总输出]
    H --> I[LoggerAgent 记录运行日志]
```

---

## Agent 模块说明

| Agent | 作用 |
|---|---|
| IntentAgent | 判断用户任务类型，如内容生成、客户回复、资料整理 |
| ContentAgent | 生成标题、正文、短视频脚本、营销文案 |
| CustomerReplyAgent | 根据客户问题生成标准化、自然的回复 |
| SummaryAgent | 将资料整理成摘要、要点和行动建议 |
| QualityAgent | 检查输出是否清晰、完整、可直接使用 |
| FinalAgent | 汇总最终答案 |
| LoggerAgent | 记录每次运行时间、任务类型、输入、输出、预估 token |

---

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/你的用户名/ai-content-customer-agent.git
cd ai-content-customer-agent
```

### 2. 创建虚拟环境

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 启动 Web Demo

```bash
streamlit run app.py
```

打开浏览器后，即可输入内容生成任务、客户问题或资料整理需求。

---

## 示例输入

### 内容生成

```text
帮我写一篇小红书文案，主题是新加坡足浴按摩店，风格真实自然，目标用户是下班后想放松的白领。
```

### 客户回复

```text
客户问：你们晚上几点关门？需要提前预约吗？第一次来有什么优惠？
```

### 资料整理

```text
请把以下信息整理成一份简短方案：我们想用 AI 提高客户回复效率，减少重复沟通，统一话术，并记录客户常见问题。
```

---

## 运行日志

每次执行后，项目会在 `logs/runs.jsonl` 中自动记录：

- 运行时间
- 任务类型
- 输入内容
- 最终输出
- 预估 token 消耗
- 执行步骤

这可以作为项目运行过程的证明材料之一。

---

## GitHub 上传建议

上传到 GitHub 后，建议你补充以下内容：

1. 在 README 里替换成你自己的真实业务场景；
2. 运行项目后截图，包括：
   - Streamlit 页面；
   - Agent 执行步骤；
   - 生成结果；
   - `logs/runs.jsonl` 运行记录；
3. 如果你接入了真实 AI API，可以补充 API 调用截图或账单截图；
4. 不建议伪造 token 或账单数据，申请材料最好和真实使用记录保持一致。

---

## 可用于申请表的项目描述

我使用 Agent 和 AI 工具搭建了一个用于内容生成和客户沟通提效的自动化工作流。项目主要解决日常工作中重复撰写文案、回复客户咨询、整理资料和优化表达的问题。系统会先识别用户输入的任务类型，再调用不同 Agent 进行内容生成、客户回复或资料总结，最后由质量检查 Agent 对结果进行复核，并记录运行日志。

相比完全人工处理，该流程可以显著减少重复沟通和初稿撰写时间，把原本需要 30-60 分钟完成的任务缩短到几分钟到二十分钟以内。项目也支持记录每次运行日志和预估 token 消耗，便于后续评估自动化效率和使用规模。

---

## 目录结构

```text
ai-content-customer-agent/
├── app.py
├── agent_flow.py
├── llm_client.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── agents/
│   ├── __init__.py
│   ├── intent_agent.py
│   ├── content_agent.py
│   ├── customer_reply_agent.py
│   ├── summary_agent.py
│   ├── quality_agent.py
│   ├── final_agent.py
│   └── logger_agent.py
├── data/
│   └── knowledge_base.json
├── examples/
│   └── sample_requests.md
└── logs/
    └── .gitkeep
```

---

## License

MIT
