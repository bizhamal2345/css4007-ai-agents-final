# Research Paper Selection — Semester Week 14 (A level)

### Title
Multi-Turn Agentic Scientific Literature Search via Workflow Induction

The system introduced in the paper is called PaperPilot.
### Authors
Jisen Li, Bingxuan Li, Nanyi Jiang, Xuying Ning, Xiyao Wang, Yifan Shen, Heng Wang, Yuqing Jian, Xiaoxia Wu, Ben Athiwaratkun, Pan Lu, Jiaxuan You, and Bingxin Zhao.
Original Public Release Date
1 July 2026 — arXiv version 1. The paper was revised on 3 July 2026.

The original public release date is within the required period: 22 June–22 December 2026.
### Paper Link
- Abstract: https://arxiv.org/abs/2607.00597
- PDF: https://arxiv.org/pdf/2607.00597
### Relevance and Technical Contribution
This paper is directly related to the AI Research Assistant Agent project because it studies how an AI agent can search scientific literature and adapt its search when the user's needs become clearer.

The authors introduce PaperPilot, a multi-turn scientific literature search agent. Instead of using the same fixed search steps for every request, PaperPilot creates an editable workflow. The workflow is represented as a directed acyclic graph (DAG). It can include keyword search, citation expansion, filtering, scoring, reranking, and evidence extraction.

The user can answer clarification questions or give feedback. The agent then changes the search workflow and runs it again. The authors train PaperPilot using workflow imitation and preference optimization.

This is relevant to my project because my AI Research Assistant also creates a research plan, searches scientific papers through OpenAlex, retrieves paper details, compares papers, and creates a literature review. PaperPilot provides a useful research direction for a future improvement: asking users to clarify their needs and adapting the search workflow.
Figure, Algorithm, or Experiment to Explain
Figure 2 — Overview of PaperPilot (PDF page 4).

The figure shows the main workflow:
1. The user provides an anchor paper and a search query.
2. PaperPilot creates a DAG of search operators.
3. The agent executes the workflow to find and rank papers.
4. The user gives feedback or answers a clarification question.
5. PaperPilot edits the workflow and repeats the search.
6. The system returns ranked papers with evidence.
A DAG is a map of steps: each box is an operation, and arrows show how information moves between operations.

The paper also evaluates PaperPilot-9B against a base Qwen3.5-9B toolset agent. In multi-turn search, Hit@5 improves from 58.0 to 77.0, MRR from 47.5 to 59.4, and nDCG@10 from 26.8 to 32.5. Workflow execution errors decrease from 9.5% to 0%.
### Eligibility and Status
The paper is an arXiv preprint. Its original public release date meets the course date requirement. A peer-reviewed publication has not been confirmed. Final acceptance of the selection is subject to instructor approval.

This paper is selected for the separate A-Level research-paper requirement. It is not part of the code or runtime implementation of the AI Research Assistant.
