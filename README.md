# Autonomous Multi-Tool ReAct Agent

**Internship Category:** Part D — Agentic AI Workflows (Week 4)  
**Domain:** Autonomous Task Planning & Tool Orchestration  
**Author:** Tikikrishna Mahanta (`tikikrishnam@gmail.com`)  
**Repository:** `https://github.com/tikikrishna-mahanta/week-4-bleep-agentic-ai-workflow`

---

## 1. Problem Statement & Objectives
Single-turn language interfaces cannot execute multi-step workflows that require querying internal knowledge bases, analyzing structured CSV files, performing exact arithmetic, and writing persistent output files. This project implements a local ReAct (Plan -> Act -> Observe -> Verify) agent with modular tool routing and transparent step-by-step trace logging.

**Objectives:**
* Decompose multi-intent natural language goals into sequential tool execution plans.
* Implement four isolated, deterministic tools: `knowledge_lookup`, `calculator` (AST-sandboxed arithmetic), `csv_analyzer`, and `save_report`.
* Log every planning step, tool argument, observation, and latency metric in an interactive Streamlit trace visualizer.
* Evaluate tool-routing accuracy, multi-step execution latency, and parser edge cases across benchmark tasks.

---

## 2. System Architecture & Tools
* **Planner (`AutonomousReActAgent.plan_steps`):** Parses natural language goals into ordered `(tool_name, argument)` pipelines.
* **Tool 1 — Knowledge Lookup:** Queries structured internship and project records.
* **Tool 2 — Safe AST Calculator:** Evaluates arithmetic expressions without unsafe `eval()` execution.
* **Tool 3 — CSV Dataset Analyzer:** Computes schema summaries and column averages using `pandas`.
* **Tool 4 — Deliverable Report Writer:** Persists synthesized findings into `outputs/agent_generated_brief.txt`.

---

## 3. Repository Structure
```text
week4-agentic-ai-workflow/
├── data/
│   └── internship_metrics.csv
├── outputs/
│   └── agent_generated_brief.txt
├── reports/
│   └── project_report.pdf
├── results/
│   ├── agent_demo_1.png
│   ├── agent_demo_2.png
│   ├── agent_evaluation.csv
│   └── agent_tool_usage.png
├── src/
│   ├── agent.py
│   └── app.py
├── tests/
├── .gitignore
├── README.md
└── requirements.txt