# Final Report


# AI Research Assistant Agent: An Autonomous Scientific Research Assistant

## Student and Submission Information

- **Student name and ID:** Kozhakhan Bizhamal
- **Selected level:** A — Advanced (target level; instructor determines eligibility).
- **Repository fork URL:** https://github.com/bizhamal2345/css4007-ai-agents-final
- **Final commit hash:** Pending final submission commit.


## Problem, Target Users and Objective

Students and researchers spend significant time finding and comparing scientific literature. This project aims to automate parts of that workflow using a controlled LLM agent.

It is intended for students, researchers and teachers. The goal is to return a structured literature review with real publication metadata, source links and explicit limitations, while avoiding unsupported claims and unauthorized tool actions.

## Implementation and Model

- Python in Google Colab.
- OpenAI GPT-4o-mini through the OpenAI API.
- OpenAlex for publication metadata and abstracts.
- Pydantic for structured data validation.
- Requests for HTTP.
- PyMuPDF for limited supported PDF excerpts.
- Unittest and mocks for repeatable testing.
- API secrets are configured in Colab Secrets.

## Architecture and Workflow

User goal and paper count → validation → LLM-generated structured plan → guarded controller → LLM-selected tool → validated tool arguments → real tool call → observation and state update → adaptation or finalization → review/reference validation → structured result and trace.

The LLM selects tools dynamically. When sufficient detailed evidence is available, the controller disables further tool calls and requests the final review.

## Tool Definitions and Permissions

| Tool | Inputs | Output / Permission |
|---|---|---|
| `search_papers` | query, max_results | Publication records; public OpenAlex read |
| `get_paper_details` | paper_id | Detailed work metadata; public OpenAlex read |
| `compare_papers` | paper_ids | Comparison data; session record read |
| `extract_paper_content` | paper_id | Limited supported arXiv PDF excerpt; restricted read |

## Execution State, Planning and Adaptation

ResearchState records the goal, target, structured plan, retrieved records, detailed/compared/extracted IDs, trace, errors, adaptations, round and call counts, status and stopping reason.

The controller can choose a different search query or source after empty results, retry temporary failures within a budget and safely stop if recovery fails.

Finalization requires the requested number of distinct source IDs, retrieved details, usable evidence and successful comparison for multiple sources. This does not establish independent scientific claim accuracy.

## Guardrails

- Code-enforced tool allowlist.
- Argument validation.
- Read-only external operations.
- Restricted arXiv URLs.
- PDF size and excerpt limits.
- Suspicious-text filtering.
- Secret redaction.
- Configurable limits and explicit stopping reasons.

**Default limits:**
- 12 model rounds.
- 18 tool attempts.
- One extra retry.
- Two consecutive failures.
- 2,200 output tokens per response.

No consequential external write tool exists; the local evidence export is explicitly controlled by the user.

Prompt injection detection is heuristic, and a global time/token budget is not claimed.

The four required guardrail scenarios (prompt injection, repeated tool failure, unauthorized action, execution limit) passed in mock tests.

## Evaluation and Results

### Automated Testing

The Week 16 counts below are confirmed by the saved executed notebook. Week 17 counts refer to the previously reported local mock run; the distributed Week 17 notebook contains no saved execution outputs yet.

A fresh local run of the standalone runner in the report-preparation environment could not start because the `openai` package was unavailable.

| Week | Passed / Total | Evidence |
|---|:---:|---|
| 12 | 8/8 | Saved improved Week 16 Colab output |
| 13 | 11/11 | Saved improved Week 16 Colab output |
| 14 | 8/8 | Saved improved Week 16 Colab output |
| 15 | 12/12 | Saved improved Week 16 Colab output |
| 16 | 9/9 | Saved improved Week 16 Colab output |
| 17 | 3/3 | Local mock tests; Colab run pending |
| **Total** | **51/51** | **Week 17 local mock suite** |

### Live Evaluation (Actual Week 16 Colab Outputs)

| Scenario | Result After Improvement | Tool Attempts Successful | Cited Sources | Time (s) |
|---|---|:---:|:---:|---:|
| Single paper | completed | 2/2 | 1 | 14.98 |
| Paper comparison | completed | 4/4 | 2 | 14.43 |
| Literature review | completed | 4/4 | 2 | 15.92 |
| **Total** | **3/3** | **10/10** | **5** | **45.33** |

Initially, two of the three tasks stopped at the round limit; only one completed (33.33%). Total time was 76.98 seconds.

The improved controller completed all three (100%), with 5/5 valid cited IDs, 0 errors and 0 blocked calls. Total time decreased by 41.12%.

These are small samples, not general accuracy or latency guarantees. No PDF was extracted in these three runs. Evidence is in `week16_evaluation_evidence.json` and `week16_live_metrics.csv`.

## Autonomous Workflow Demonstration

In the saved Week 16 comparison example, the model selected:

1. `search_papers` (five records).
2. `get_paper_details` twice.
3. `compare_papers`.

The controller finalized in round five. The run recorded two cited sources and no errors.

The Week 17 demo displays the research plan, tool outcomes, review, references, limitations and metrics and can save a complete sanitized execution trace.

**Week 17 live demonstration result and trace:** Pending Colab execution; attach `week17_demo_evidence.json` after a real run.

## Limitations and Future Work

Full-text support is limited to direct arXiv PDFs and excerpts; the evaluation used abstracts and metadata.

Reference-ID checks are not independent fact checking. The language model may still produce unsupported interpretation, and heuristic injection filtering is not exhaustive.

Broader evaluation, more robust claim-level evidence alignment and wider licensed full-text access are potential future improvements.

## Research Paper Selection

PSE: Analyzing Long-Horizon LLM Agents by Decomposing Tool Use into Planning, Selection, and Execution — Lang Cao and Hanbing Liu. Original public release: 26 November 2026 (arXiv v1). https://arxiv.org/abs/2611.36134

The paper introduces PSE, a controlled evaluation framework that separates long-horizon tool use into planning, tool selection, and tool execution. The researchers replace one component at a time with a weaker LLM while keeping the other two fixed, then measure final task success.

This paper was selected because the AI Research Assistant also uses a multi-step tool workflow: it creates a research plan, selects tools such as search_papers and get_paper_details, validates their arguments, executes them, and uses the results to decide the next action. PSE provides a useful framework for explaining these responsibilities. It is an evaluation framework, not a new language model. The project does not reproduce the PSE experiment or use separate models for the three components.

Figure 1 (PDF page 1) shows the cycle: planning decides whether to search, execute, or finish; selection chooses an API; execution prepares its arguments; the tool returns an observation; and the agent uses the result to plan the next step.

The paper evaluates the framework on AutomationBench: 600 simulated tasks across six business domains, one run per task, and a maximum of 50 logical turns. The main metric is Pass@1. Table 1 reports 33% for the control model, 19% when planning is weakened, 26% when selection is weakened, and 23% when execution is weakened. The largest decline occurs when planning is weakened.

Data-quality note: Section 4.2 reports a different baseline and planning score (29% and 15%), while Table 1 reports 33% and 19%. The presentation uses the Table 1 values and identifies the inconsistency rather than combining the two sets.

The paper's limitations include the use of six simulated business domains, one run per task, a limited set of models, and the internal numerical inconsistency. It is an arXiv preprint; peer-reviewed publication has not been confirmed, and instructor approval remains subject to course requirements.
## Setup and Reproduction

1. Open `src/AI_Research_Assistant_Week17.ipynb` in Google Colab.
2. Enable `OPENAI_API_KEY` and `OPENALEX_API_KEY`.
3. Execute cells in order.
4. Automated tests are embedded in the notebook.

A separate offline runner, `tests/run_notebook_tests.py`, is also provided.

From the repository root with Python installed, use:

```bash
python -m pip install openai pydantic requests pymupdf
python tests/run_notebook_tests.py
```

The offline runner uses mocked API responses and does not require API keys.

For a live demonstration, run the final demo using a new research question and 1–5 sources. Review the true status and save sanitized JSON evidence if requested.

Re-run the optional Week 16 benchmark only if desired.

## Weekly Development and Submission

| Week | Milestone | Evidence / Deliverable |
|---|---|---|
| 10 | Proposal and architecture | `reports/proposal.md`, `reports/week-10.md` |
| 11 | Initial LLM integration | Week 11 notebook and report |
| 12 | OpenAlex search and validation | Week 12 notebook and report, 8 tests |
| 13 | Dynamic tool selection | Week 13 notebook and report, 11 new tests |
| 14 | State and autonomous workflow | Week 14 notebook and report, 8 new tests, paper selection |
| 15 | Guardrails and recovery | Week 15 notebook and report, 12 new tests |
| 16 | Evaluation and improved finalization | Improved Week 16 notebook and report, 9 new tests, live metrics |
| 17 | Final demonstration and documentation | Week 17 notebook, report, README, final report, 3 new mock tests |

Week 17 prepares the final notebook and documentation.

Reports must match actual repository activity; no backdating or fabricated commits.

Upload the weekly notebooks, reports, test evidence and final deliverables to the required fork.

Complete the real repository link, commit references and final live result before submission.

## AI Coding Assistant Disclosure

ChatGPT assisted with implementation, debugging, testing, code comments and documentation.


## Submission Status

- [x] Final notebook and documentation: prepared.
- [x] Improved Week 16 execution evidence: available, with 48/48 automated tests and 3/3 live tasks.
- [ ] Week 17 executed Colab notebook and live trace: not yet provided for this report.
- [ ] GitHub final commit hash: to be recorded after all final files are committed.
- [ ] Research paper presentation: outline prepared; full-text numerical results and instructor approval remain to be checked.
- [x] Public website: not required by the supplied course specification; the application is demonstrated directly in Google Colab.

## Conclusion

The agent implements a multi-step research workflow with four registered tools, explicit state, dynamic decisions, guarded execution and structured source-linked outputs.

The improved Week 16 live evaluation showed successful completion of three defined scenarios, and the Week 17 local mock suite passed 51 tests.

Final live execution, repository verification and the research-paper defense remain necessary before claiming full submission completion.
