from agents.intent_agent import IntentAgent
from agents.content_agent import ContentAgent
from agents.customer_reply_agent import CustomerReplyAgent
from agents.summary_agent import SummaryAgent
from agents.quality_agent import QualityAgent
from agents.final_agent import FinalAgent
from agents.logger_agent import LoggerAgent
from llm_client import estimate_tokens


def run_agent_workflow(user_input: str) -> dict:
    """Run the full multi-agent workflow."""

    steps = []

    intent_agent = IntentAgent()
    task_type = intent_agent.run(user_input)
    steps.append(
        {
            "agent": "IntentAgent - 意图识别",
            "output": f"识别结果：{task_type}",
        }
    )

    if task_type == "内容生成":
        draft_agent = ContentAgent()
    elif task_type == "客户回复":
        draft_agent = CustomerReplyAgent()
    else:
        draft_agent = SummaryAgent()

    draft_output = draft_agent.run(user_input)
    steps.append(
        {
            "agent": f"{draft_agent.name} - 初稿生成",
            "output": draft_output,
        }
    )

    quality_agent = QualityAgent()
    quality_report = quality_agent.run(user_input, draft_output)
    steps.append(
        {
            "agent": "QualityAgent - 质量检查",
            "output": quality_report,
        }
    )

    final_agent = FinalAgent()
    final_output = final_agent.run(task_type, draft_output, quality_report)
    steps.append(
        {
            "agent": "FinalAgent - 最终汇总",
            "output": final_output,
        }
    )

    usage = {
        "input_tokens": estimate_tokens(user_input),
        "output_tokens": estimate_tokens(final_output + quality_report),
    }
    usage["total_tokens"] = usage["input_tokens"] + usage["output_tokens"]

    result = {
        "task_type": task_type,
        "steps": steps,
        "final_output": final_output,
        "usage": usage,
    }

    LoggerAgent().run(user_input=user_input, result=result)
    return result
