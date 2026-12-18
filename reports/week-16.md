
# Semester Week 16 Progress Report

### Completed Work
- Evaluated the complete AI Research Assistant Agent (Level A).
- Replaced the deprecated `fitz` import with `pymupdf`.
- Improved reference validation and rejection of duplicate citations and sources without usable evidence.
- Added automated evaluation metrics and JSON/CSV export.
- Ran 46 automated tests in Google Colab, including all four mandatory guardrail scenarios.
- Ran three live research tasks using OpenAI and OpenAlex.
- Analyzed two unsuccessful tasks and implemented an early finalization improvement.
- Added two regression tests for finalization after collecting sufficient evidence.
- Prepared the outline for the research paper presentation.
- Re-ran the improved notebook in Google Colab: 48/48 automated tests and 3/3 live scenarios completed.

### Important Commits
- **Commit hash and link:** Pending actual GitHub upload.
- **Description:** Week 16 evaluation, reliability improvements, regression tests, and evaluation documentation.

### Current Functionality
The agent plans research, searches for publications, retrieves details, compares publications, extracts text from supported arXiv PDFs, validates reference identifiers, and generates structured literature reviews. It tracks state, permissions, execution budgets, failures, and tool outcomes.

### Initial Automated Evaluation (Google Colab)

| Test Group | Passed | Total |
|---|:---:|:---:|
| Week 12 | 8 | 8 |
| Week 13 | 11 | 11 |
| Week 14 | 8 | 8 |
| Week 15 | 12 | 12 |
| Week 16 | 7 | 7 |
| **Total** | **46** | **46** |

**Mandatory guardrails:** 4/4 passed (prompt injection, repeated tool failure, unauthorized action, execution limit).

### Initial Live Evaluation (Google Colab)

| Scenario | Status | Allowed Calls Successful | Blocked Calls | Time (s) |
|---|---|:---:|:---:|---:|
| E1: Single paper | limit_reached | 8/8 | 3 | 30.06 |
| E2: Paper comparison | limit_reached | 10/10 | 0 | 30.24 |
| E3: Literature review | completed | 4/4 | 0 | 16.68 |

- **Task completion:** 1/3 (33.33%).
- **Successful permitted tool attempts:** 22/22 (100%); 3 additional calls were blocked.
- **Reference ID validity and usable evidence coverage:** 2/2 (100%) for the completed task only. These values do not demonstrate scientific claim accuracy.
- **Total elapsed time:** 76.98 seconds.
- No PDF was extracted in the live evaluation; the completed review used abstracts and metadata.
- Exported `week16_evaluation.json` and `week16_live_metrics.csv`.

### Problems Encountered
Two live scenarios exhausted the 12-round model budget. The logs show repeated tool calls and, in the single-paper scenario, blocked PDF extraction attempts. A successful tool call did not guarantee successful completion of the overall research task. Full-text access remained limited.

### Solutions
Added a readiness check that identifies enough detailed sources with usable evidence. For comparison tasks, the sources must belong to a successful comparison. Once sufficient evidence is available, the controller requests the final structured response with tool selection disabled. Existing permissions, validation, retry limits and stopping conditions remain active. Two regression tests cover the single-source and comparison finalization paths.

### Re-evaluation After Improvement (Google Colab)

| Test Group | Passed | Total |
|---|:---:|:---:|
| Week 12 | 8 | 8 |
| Week 13 | 11 | 11 |
| Week 14 | 8 | 8 |
| Week 15 | 12 | 12 |
| Week 16 | 9 | 9 |
| **Total** | **48** | **48** |

All four mandatory guardrail scenarios passed again (4/4). Automated tests use simulated API responses.

### Improved Live Evaluation

| Scenario | Status | Successful Tool Attempts | Cited Sources | Rounds | Time (s) |
|---|---|:---:|:---:|:---:|---:|
| E1: Single paper | completed | 2/2 | 1 | 3 | 14.98 |
| E2: Paper comparison | completed | 4/4 | 2 | 5 | 14.43 |
| E3: Literature review | completed | 4/4 | 2 | 5 | 15.92 |
| **Total** | **3/3 completed** | **10/10** | **5** | **13** | **45.33** |

The improved notebook's saved live evaluation outputs show:
- **Task completion:** 3/3 (100%).
- **Successful permitted tool attempts:** 10/10 (100%).
- **Reference identifier validity:** 5/5 (100%).
- **Usable evidence coverage:** 100% according to the notebook's metric.
- **Errors:** 0; blocked tool calls: 0.
- **Evaluation export:** Successful (`week16_evaluation.json`, `week16_live_metrics.csv`).

### Before-and-after Comparison

| Metric | Initial | Improved |
|---|:---:|:---:|
| Automated tests passed | 46/46 | 48/48 |
| Mandatory guardrails passed | 4/4 | 4/4 |
| Live tasks completed | 1/3 | 3/3 |
| Task completion rate | 33.33% | 100% |
| Successful permitted tool attempts | 22/22 | 10/10 |
| Total live elapsed time (s) | 76.98 | 45.33 |

Elapsed time decreased by 31.65 seconds (41.12%). These results are based on three live tasks per evaluation and do not establish general performance across all topics. The improved evaluation did not extract any full-text PDFs; it relied on abstracts and metadata. Valid reference IDs and evidence coverage do not establish the factual accuracy of every generated scientific claim.

### What I Learned
Automated tests and live end-to-end evaluations measure different aspects of agent reliability. A model can execute tools correctly but fail to complete its goal within a budget. State-based stopping and finalization rules can reduce unnecessary actions, while reference validation helps prevent unsupported citations.

### Next Week
Finalize the application and README, preserve the evaluation results, record the actual GitHub repository URL and commit hash, complete the final report, and prepare the live demonstration and research paper presentation. Verify the paper details against the original publication before the defense.
