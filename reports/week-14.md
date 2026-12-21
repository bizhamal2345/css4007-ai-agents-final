# Semester Week 14 Progress Report

### Completed Work
The Week 14 milestone extends the AI Research Assistant Agent (Level A) with an autonomous research workflow.
- Integrated structured research planning with LLM-selected tool calls.
- Implemented explicit research state, including retrieved papers, detailed records, comparison coverage, errors, adaptations and execution counters.
- Added a fourth tool, extract_paper_content, for supported open arXiv PDFs.
- Added conditional adaptation, bounded execution and stopping conditions.
- Implemented structured literature review generation and reference ID validation.
- Added JSON state persistence and execution tracing.
- Ran the previous and new automated tests in Google Colab.
- Demonstrated an end-to-end workflow using the live OpenAI and OpenAlex APIs.
- Selected a recent scientific paper about agent-based scientific literature search for the separate A-Level research-paper requirement.
The Week 14 milestone was verified in the supplied Colab notebook on December 18, 2026. This report describes the milestone and does not assert that the work was committed during the original November 30–December 6 reporting window.
### Important Commits
- Commit hash: Pending — insert the actual GitHub commit hash after uploading the notebook.
- Description: Implement autonomous research workflow, state management, PDF extraction and Week 14 tests.
- Link: Pending — insert the actual GitHub commit URL after uploading.
Current Functionality
The agent accepts a research question and requested number of papers. It generates a structured plan, selects tools through OpenAI tool calling, updates its research state, and produces a literature review with references retrieved from OpenAlex.

Four registered tools:
- search_papers
- get_paper_details
- compare_papers
- extract_paper_content
Automated test results
Test suite	Passed	Total
Week 12	8	8
Week 13	11	11
Week 14	8	8
Total	27	27
The Week 14 tests covered end-to-end adaptation, repeated tool failure limits, PDF URL restrictions, PDF extraction, premature completion, invalid references, state persistence and unauthorized tools. These automated tests use controlled or simulated dependencies rather than live model calls.
Live demonstration
Research topic: adaptive learning in mathematics education.

Requested number of papers: 2.

Observed execution:
1. Round 1: search_papers returned 5 papers.
2. Round 2: compare_papers returned comparison data.
3. Round 3: get_paper_details retrieved details.
4. Round 4: get_paper_details retrieved details.
5. The agent produced the final structured review.
Results:
- Status: completed.
- Model rounds: 5.
- Tool calls: 4.
- Retrieved papers: 5.
- Selected and referenced papers: 2.
- Recorded errors: 0.
- Recorded adaptations: 0 in the live demonstration.
- State saved: True (week14_research_state.json).
Verified reference identifiers in the saved output:
- https://openalex.org/W4386454522 — Analyzing the Effectiveness of AI-Powered Adaptive Learning Platforms in Mathematics Education (2022). https://doi.org/10.47667/ijphr.v3i1.226
- https://openalex.org/W4416138948 — Adaptive Learning Systems In Mathematics Education (2025). https://doi.org/10.37547/ijp/volume05issue10-29
The review included an overview, findings, limitations and research gaps. Reference validation checked retrieved paper identifiers and required research steps, not the factual accuracy of every individual claim.
Problems Encountered
The live run completed without recorded tool errors. However, the notebook displayed a FutureWarning for the fitz import. This did not prevent the tests or the live workflow from completing.

The live review relied on abstracts and metadata rather than full PDF text. PDF extraction was tested automatically but was not selected by the model in the recorded live run. The supported PDF scope is currently restricted to direct arXiv HTTPS PDF links obtained from retrieved metadata.

Adaptation was demonstrated in a controlled test, but no adaptation was needed during the successful live run.
### Solutions
The workflow uses a structured research state and validates tool requests before execution. It checks whether the required number of retrieved, detailed and compared papers is represented in the final review before allowing a completed status. It saves the research state to a local JSON file and checks that the file exists.

Conditional adaptation and bounded execution were implemented and tested using simulated scenarios. PDF access is restricted by URL and document size, page and text limits. The deprecated fitz import can be replaced with import pymupdf in the next revision.
### What I Learned
I learned how autonomous agents combine planning, tool selection, execution and state updates. I also learned why an agent needs explicit completion conditions, how controlled tests can simulate tool failures, and how reference validation can reduce unsupported citations. I understood the distinction between verifying source identifiers and verifying individual factual claims, and between abstract-based analysis and full-text analysis.
### Next Week
During the Week 15 milestone, I plan to:
- Strengthen tool permissions and argument validation.
- Improve prompt injection defenses and separation of untrusted source content.
- Expand configurable execution limits and error recovery.
- Test the four mandatory guardrail scenarios.
- Improve execution traceability and protect secrets in logs.
- Explain why the read-only research tools do not require approval for external modifications.
- Improve PDF import compatibility and document remaining evidence limitations.
Expected deliverable: reliability and guardrail test results.
### AI Assistance
ChatGPT assisted with notebook implementation, test design and report drafting. The notebook was executed in Google Colab, and the results above are based on the saved notebook outputs.
### A-Level Research Paper Selection
The selected paper is Multi-Turn Agentic Scientific Literature Search via Workflow Induction, which introduces the PaperPilot system.
- Authors: Jisen Li, Bingxuan Li, Nanyi Jiang, Xuying Ning, Xiyao Wang, Yifan Shen, Heng Wang, Yuqing Jian, Xiaoxia Wu, Ben Athiwaratkun, Pan Lu, Jiaxuan You and Bingxin Zhao.
- Original public release: 1 July 2026 (arXiv v1).
- Link: https://arxiv.org/abs/2607.00597
- PDF: https://arxiv.org/pdf/2607.00597
The paper is directly relevant to the AI Research Assistant because it studies an AI agent that searches scientific papers, asks for clarification, and changes its search workflow using user feedback. Its main technical contribution is an editable search workflow represented as a directed acyclic graph (DAG). The workflow can use keyword search, citation expansion, filtering, scoring, reranking and evidence extraction.

For the presentation, Figure 2 (PDF page 4) will be explained. It shows how PaperPilot builds a search workflow from an anchor paper and a user query, executes the search, receives feedback, edits the workflow and returns ranked papers with evidence.

The paper's multi-turn evaluation reports that PaperPilot-9B improves Hit@5 from 58.0 to 77.0, MRR from 47.5 to 59.4, and nDCG@10 from 26.8 to 32.5 compared with the base Qwen3.5-9B toolset agent. Workflow execution errors decrease from 9.5% to 0%.

This selection replaces the earlier PSE paper selection because PaperPilot focuses directly on scientific literature search. It is a separate research-paper requirement and was not integrated into the Week 14 code. The paper is an arXiv preprint; peer-reviewed publication has not been confirmed. Instructor approval is still required.
