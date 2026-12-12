import streamlit as st
from agent import AutonomousReActAgent

st.set_page_config(page_title="Autonomous ReAct Agent", page_icon="🤖", layout="centered")
agent = AutonomousReActAgent()

st.title("🤖 Autonomous Multi-Tool ReAct Agent")
st.write("Enter a multi-step goal. The agent decomposes the task, executes modular tools sequentially, and logs its full reasoning trace.")

preset = st.selectbox(
    "Choose a sample multi-step goal or type your own below:",
    [
        "Look up Week 1 crop recommendation and Week 2 fashion classification accuracy, calculate (99.55 + 90.95) / 2, and save a summary report.",
        "Analyze the internship CSV dataset and calculate 2.07 - 0.05.",
        "Retrieve details about the Week 3 RAG assistant and BLEEP internship.",
        "Custom Goal"
    ]
)

goal = st.text_input("Agent Goal:", value="" if preset == "Custom Goal" else preset)

if st.button("Execute Agent Workflow", type="primary") and goal.strip():
    result = agent.run(goal)

    st.subheader("Final Synthesized Output")
    st.success(result["final_answer"])
    st.caption(f"Total Tool Calls: {result['steps_count']} | Execution Time: {result['latency_sec']}s")

    st.subheader("Step-by-Step ReAct Execution Trace")
    for step in result["trace"]:
        with st.expander(f"Step {step['step']} — {step['phase']} ({step['action']})", expanded=True):
            st.write(f"**Thought:** {step['thought']}")
            st.info(f"**Observation:** {step['observation']}")