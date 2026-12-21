# Research Paper Selection — Semester Week 14 (A level)

### Selected paper
PSE: Analyzing Long-Horizon LLM Agents by Decomposing Tool Use into Planning, Selection, and Execution

Authors: Lang Cao and Hanbing Liu
Original public release: 26 November 2026 (arXiv v1)
Subject: Computer Science — Artificial Intelligence
arXiv: https://arxiv.org/abs/2611.36134
PDF: https://arxiv.org/pdf/2611.36134
Why I selected this paper
I selected this paper because my project is also an AI agent that uses tools to complete a multi-step task. My AI Research Assistant creates a research plan, selects tools such as search_papers and get_paper_details, executes them, and uses the results to decide what to do next.

The paper studies the same important parts of an agent: planning, tool selection, and tool execution. It helps me understand why each part matters and why a good plan can affect the whole task.
### Problem addressed
AI agents often need many tool calls to complete a long task. A mistake in an early step can affect later steps. Earlier evaluations often measured the final success of an agent or tested separate skills, but did not clearly show how weakening one component affects the complete task.
### Main contribution
The authors introduce PSE, a controlled evaluation framework. PSE separates the agent workflow into three parts:
1. Planning: decide whether to search for a tool, execute an available tool, or finish the task.
2. Selection: choose the correct API from the available tool list.
3. Execution: prepare the arguments that the selected API needs.
The researchers use a strong model for all three parts, then replace only one part at a time with a weaker model. The other two parts stay the same. This makes it possible to compare the effect of each component on final task success.

PSE is an evaluation framework, not a new language model.
Figure to explain
Figure 1 — PSE decomposition of long-horizon tool use (PDF page 1).

The figure shows a repeated cycle:
- The planner decides the next step.
- The selector chooses an API.
- The executor prepares the API arguments.
- The tool runs and returns an observation.
- The agent uses that observation to plan the next step.
The planner can also search for more tools or finish the task. This cycle continues until the task is complete.
### Evaluation method
The paper uses AutomationBench:
- 6 simulated business domains: Sales, Marketing, Operations, Support, Finance, and HR.
- 100 tasks in each domain, for 600 tasks in total.
- One run per task.
- A maximum of 50 logical agent turns.
- Main metric: Pass@1, the share of tasks that pass all final checks after one run.
The control uses Claude-Opus-5.5 for planning, selection, and execution. The researchers then replace one component at a time with Claude-Haiku-5.5.
### Main results
The values below are copied from Table 1 of the paper:
Configuration	Overall Pass@1
Claude-Opus-5.5 in all three parts	33%
Weaker planning component	19%
Weaker selection component	26%
Weaker execution component	23%
The largest decrease occurs when planning is weakened. This supports the authors' conclusion that planning is an important bottleneck in the tested tasks. The paper also reports that adding domain-specific instructions and a prepared tool library improves performance.

Important data note: Section 4.2 gives a different baseline and planning result (29% and 15%), while Table 1 reports 33% and 19%. The presentation uses the Table 1 values and clearly notes this inconsistency instead of mixing the two sets of numbers.
Limitations
- The benchmark covers six simulated business domains, not every real-world task.
- Each task is run once, so the study does not show variation across repeated runs.
- The evaluation uses a limited set of model versions.
- The paper contains an inconsistency between Table 1 and the results discussion.
- The paper is an arXiv preprint; peer-reviewed publication is not confirmed.
Connection to my project
My AI Research Assistant follows a similar tool-use cycle:
- It creates a research plan.
- It selects a search or paper-detail tool.
- It validates the arguments and executes the tool.
- It uses the returned paper information to decide the next step.
- It stops when it has enough information to create the literature review.
The PSE paper is useful for explaining this architecture. My project does not reproduce the PSE experiment and does not use separate models for planning, selection, and execution.
### Status
Selected for the CSS 4007 A-Level research-paper presentation. Final acceptance is subject to the instructor's requirements.
