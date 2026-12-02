# InsightFlow AI — Design Decisions, Limitations and Future Improvements

## 1. Design Decisions

InsightFlow AI was developed as a modular autonomous research and decision-making agent using Python and Streamlit.

The system accepts natural-language goals and uses a planner to divide them into smaller execution steps. The executor coordinates the workflow and selects the required tools based on the user's goal.

Two tools are implemented:

- **Web Search:** Collects relevant information from online sources using DuckDuckGo Search.
- **Calculator:** Performs mathematical calculations using a safe expression evaluator.

A validation module checks the collected results, while a decision engine determines whether the task was completed successfully or whether the available information was insufficient.

The analyzer removes duplicate URLs, ranks research results by relevance, and generates a structured Markdown report. Execution history is stored in JSON format.

A retry mechanism was implemented to improve reliability. A deliberately simulated Web Search timeout was used to test failure recovery. The first attempt failed, while the second attempt succeeded and returned three mocked sources.

## 2. Limitations

- The planner uses keyword-based task identification rather than advanced language-model reasoning.
- Search quality depends on the availability and relevance of external search results.
- The calculator currently supports simple mathematical expressions.
- The system does not independently verify every claim against authoritative sources.
- The failure-recovery demonstration uses mocked search results rather than a real external-service outage.

## 3. What I Would Do Differently With More Time

With additional development time, I would integrate a large language model for more flexible planning and reasoning, add more external tools and APIs, improve source credibility verification, and introduce more comprehensive automated tests.

I would also improve the agent's ability to handle ambiguous instructions and evaluate the quality of its final answers.

## Conclusion

InsightFlow AI demonstrates a modular agentic workflow combining goal decomposition, tool orchestration, validation, decision-making, error recovery, execution history, and structured report generation.