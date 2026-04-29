import streamlit as st
from agent_flow import run_agent_workflow


st.set_page_config(
    page_title="AI Content & Customer Reply Agent",
    page_icon="🤖",
    layout="wide",
)


st.title("🤖 AI Content & Customer Reply Agent")
st.caption("内容生成 / 客户回复 / 资料整理 多 Agent 自动化工作流")


with st.sidebar:
    st.header("使用说明")
    st.write(
        "输入一段任务需求，系统会自动识别任务类型，并按 Agent 流程生成结果。"
    )
    st.markdown(
        """
        **支持场景：**
        - 内容生成
        - 客户咨询回复
        - 资料整理总结
        """
    )
    st.divider()
    st.caption("运行结果会自动写入 logs/runs.jsonl")


example = """帮我写一篇小红书文案，主题是新加坡足浴按摩店，风格真实自然，目标用户是下班后想放松的白领。"""

user_input = st.text_area(
    "请输入你的任务需求",
    value=example,
    height=180,
)

col1, col2 = st.columns([1, 4])

with col1:
    run_button = st.button("开始运行 Agent", type="primary", use_container_width=True)

if run_button:
    if not user_input.strip():
        st.warning("请先输入任务需求。")
    else:
        with st.spinner("Agent 正在执行任务..."):
            result = run_agent_workflow(user_input)

        st.success("运行完成")

        st.subheader("1. 意图识别")
        st.info(f"任务类型：{result['task_type']}")

        st.subheader("2. Agent 执行步骤")
        for step in result["steps"]:
            with st.expander(step["agent"], expanded=True):
                st.write(step["output"])

        st.subheader("3. 最终输出")
        st.markdown(result["final_output"])

        st.subheader("4. 运行数据")
        m1, m2, m3 = st.columns(3)
        m1.metric("预估输入 token", result["usage"]["input_tokens"])
        m2.metric("预估输出 token", result["usage"]["output_tokens"])
        m3.metric("总 token", result["usage"]["total_tokens"])

        st.download_button(
            label="下载本次输出",
            data=result["final_output"],
            file_name="agent_output.md",
            mime="text/markdown",
        )
