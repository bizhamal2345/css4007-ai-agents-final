# Semester Week 13 Progress Report

### Completed Work
- Integrated three LLM-callable tools: search_papers, get_paper_details, and compare_papers.
- Registered tool schemas with the OpenAI Chat Completions API and enabled automatic tool selection (tool_choice="auto").
- Implemented a tool dispatcher with an allowlist and argument validation.
- Returned tool results to the model as JSON and maintained a collection of retrieved papers during each request.
- Added initial limits for model rounds and tool calls, error handling, and tool execution logs.
- Ran the Week 12 regression tests and the new Week 13 tests in Google Colab.
- Demonstrated live search, retrieval, comparison, and a question that required no tools.
Important Commits
- Commit hash: Pending — the Week 13 commit has not been verified.
- Description: Integrate three research tools and demonstrate model-selected tool execution.
- Link: Pending — insert the actual GitHub commit URL after pushing.
Current Functionality
The application uses GPT-4o-mini and OpenAlex to answer scientific research questions. The model selects tools dynamically rather than following a fixed sequence. The comparison tool uses retrieved metadata and available abstracts; it identifies shared abstract terms and returns the selected records.
Automated test results
Test suite	Passed	Total
Week 12 regression tests	8	8
Week 13 integration tests	11	11
Total	19	19
These automated tests use controlled or mocked responses where appropriate. Live API demonstrations were run separately.
Live tool execution
The request asked for two scientific papers about adaptive learning in mathematics education and a comparison. The saved notebook output shows:
Round 1: search_papers -> 5 papers
Round 2: get_paper_details -> Data returned
Round 2: get_paper_details -> Data returned
Round 3: compare_papers -> Data returned
STATUS: completed
The final response compared two retrieved publications:
- Murshid Al Yaarubi (2025), AI-Powered Adaptive Learning in Mathematics Education: A Bibliometric Analysis of Studies Published in Scopus (2015–2024). https://doi.org/10.6007/ijarbss/v15-i12/27141
- Paul Cobb, Qing Zhao, and Jana Višňovská (2008), Learning from and Adapting the Theory of Realistic Mathematics Education. https://doi.org/10.4000/educationdidactique.276
A separate live request retrieved details for OpenAlex work W7108717871 using one tool call. A general question about the meaning of DOI was answered with zero tool calls. Both demonstrations returned STATUS: completed.
Problems Encountered
- The application must prevent invalid arguments, unauthorized tools, and comparison of papers that have not been retrieved.
- The model can return incomplete responses, and external API requests can fail.
- The search demonstration retrieved five candidates for a request asking for two papers; the final response selected two. The second paper is less directly related to AI-powered adaptive learning, so relevance ranking needs improvement.
- The current comparison is based on metadata and abstracts, not full-text analysis. The generated interpretation and source claims have not been independently verified against full papers.
Solutions
- Used a tool allowlist and checked required argument names and values before dispatch.
- Restricted comparison to previously retrieved, distinct paper IDs.
- Added structured JSON tool responses, failure messages, and execution limits.
- Preserved source identifiers and links from retrieved records.
- Instructed the model to distinguish available abstracts from full text and acknowledge missing information.
- Added automated tests covering tool registration, dispatch, invalid arguments, unauthorized calls, failures, execution limits, and tool-free responses.
### What I Learned
I learned how LLM function calling works, how JSON tool schemas describe available operations, and how an application executes model-selected tools. I also learned how to return tool outputs to the model, validate arguments, record execution logs, and distinguish mocked tests from live API demonstrations.
### Next Week
- Implement explicit research state and persistent progress records.
- Add structured planning and conditional adaptation.
- Define and verify stopping conditions and completion criteria.
- Improve source relevance and citation verification.
- Add safe full-text PDF extraction if accessible.
- Select a recent eligible scientific paper for the A-level defense.
