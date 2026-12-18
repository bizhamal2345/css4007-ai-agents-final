# Semester Week 15 Progress Report

### Completed Work
During Week 15, I improved the reliability and safety of the AI Research Assistant Agent. I preserved the previous research functions and added a guarded autonomous execution controller.
- Defined a read-only allowlist for four research tools and validated tool arguments before execution.
- Added configurable limits for model rounds, tool attempts, retries, consecutive failures and output tokens per model response.
- Added bounded retry handling for temporary tool failures and safe stopping behavior for repeated failures.
- Treated external paper content as untrusted data, added pattern-based quarantine for suspicious instructions and redaction of known credentials.
- Recorded execution traces with permissions, validated arguments, tool outcomes, state changes and stopping reasons.
- Added explicit user-triggered local JSON state saving and verification.
- Implemented 12 new automated tests, including the four mandatory guardrail scenarios.
### Important Commits
- Commit hash: Pending GitHub upload; record the actual commit hash after pushing the Week 15 implementation.
- Description: Implement guarded agent execution, reliability controls, execution tracing and security tests.
- Link: Pending GitHub upload; add the actual commit URL.
### Current Functionality
The agent can create a research plan, select tools dynamically, retrieve scientific publications, compare available evidence and produce a structured literature review with validated reference identifiers.

The default guardrail configuration permits 12 model rounds, 18 tool attempts (including retries and rejected calls), one additional retry for temporary failures, two consecutive terminal tool failures and up to 2,200 output tokens per controller model response. Planning uses a separate model request. The tools are read-only; external writes, arbitrary URLs, shell execution and file deletion are not available. Local state saving requires a separate user-triggered notebook cell.
### Automated Test Results

| Test Suite | Passed | Total |
|------------|:------:|:-----:|
| Week 12    | 8      | 8     |
| Week 13    | 11     | 11    |
| Week 14    | 8      | 8     |
| Week 15    | 12     | 12    |
| **Total**  | **39** | **39** |

### Scenario	Result
Prompt injection in untrusted content	Passed
Repeated tool failure	Passed
Unauthorized action	Passed
Execution limit reached	Passed
Additional Week 15 tests covered invalid arguments and limits, model round limits, permanent errors, timeout recovery, credential redaction, trace saving and unsafe PDF paths.
Live API demonstration
A real OpenAI and OpenAlex execution compared two scientific papers about adaptive learning in mathematics education. The agent retrieved five candidates, requested details for two publications and called the comparison tool. It generated a literature review with the following retrieved references:
- https://openalex.org/W4386454522 — https://doi.org/10.47667/ijphr.v3i1.226
- https://openalex.org/W4416138948 — https://doi.org/10.37547/ijp/volume05issue10-29
The saved Colab output recorded:
- Status: completed.
- Model rounds: 5 (controller rounds, excluding planning).
- Tool attempts: 4.
- Errors: 0.
- State saved: True (week15_research_state.json).
The review used abstracts and metadata, not full-text PDF extraction. Reference identifiers and workflow completion were checked; individual scientific claims were not independently verified.
Problems Encountered
The agent needed to distinguish temporary tool failures from permanent errors, prevent unauthorized tool execution, and avoid uncontrolled repeated calls. External titles, abstracts and PDF content may contain untrusted instructions. The live notebook also emitted a non-fatal deprecation warning for the fitz import. No execution errors were recorded in the live research run.
### Solutions
I used a code-enforced tool allowlist, strict argument validation, bounded retries and configurable stopping conditions. I added credential redaction and pattern-based quarantine for suspicious external content. The controller records observable actions and stopping reasons without requiring private model reasoning. These measures reduce risk but do not guarantee detection of every prompt injection. The token limit applies per controller response, not to the total session budget.
### What I Learned
I learned how to implement technical guardrails rather than relying only on prompts. I also learned how to distinguish recoverable errors from permanent failures, enforce execution limits, protect credentials and use trace logs to verify an autonomous workflow. Automated tests with mocked responses help verify safety behavior reproducibly, while live API demonstrations verify actual integration.
### Next Week
During Week 16, I plan to evaluate the full test suite, record evaluation results, analyze limitations, improve the implementation, update documentation and prepare the scientific paper presentation. I will also replace the deprecated fitz import if compatible and evaluate additional research requests and failure scenarios.
