# InsightFlow AI
### Autonomous Research & Decision-Making Agent

InsightFlow AI is an autonomous research and decision-making agent built using Python and Streamlit. It accepts natural-language goals, creates an execution plan, uses external tools to collect information or perform calculations, validates results, handles tool failures through retries, and generates structured research reports.

## Features

- **Natural-Language Goal Input:** Accepts high-level goals from users.
- **Autonomous Planning:** Breaks goals into smaller execution steps.
- **Tool Integration:** Uses Web Search and Calculator tools.
- **Failure Recovery:** Retries failed web searches and records execution status.
- **Result Validation:** Checks collected results for completeness.
- **Decision Engine:** Determines whether the task was successful or information was insufficient.
- **Research Analysis:** Removes duplicate sources and ranks findings by relevance.
- **Execution History:** Stores previous executions.
- **Report Generation:** Generates structured Markdown research reports.
- **Streamlit Interface:** Provides an interactive web interface.

## Technology Stack

- Python
- Streamlit
- DuckDuckGo Search (DDGS)
- Regular Expressions
- AST-based safe calculator
- JSON
- Pytest

## Project Structure

```text
InsightFlow_AI/
│
├── app.py
├── README.md
├── architecture.md
├── DESIGN_WRITEUP.md
├── requirements.txt
├── .env
│
├── agent/
├── tools/
├── data/
├── reports/
│
├── sample_runs/
│   ├── 01_research_run.md
│   ├── 02_calculator_run.md
│   └── 03_failure_recovery.md
│
├── test_failure_recovery.py
└── test_agent_failure.py
```

*The structure above represents the intended project layout. Update it if your actual folders or files differ.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd InsightFlow_AI
```

Alternatively, download and extract the project ZIP file.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

From the main project directory, execute:

```bash
streamlit run app.py
```

Streamlit will open the InsightFlow AI application in your web browser.

## How to Use

1. Open the InsightFlow AI application.
2. Enter a natural-language goal in the goal input box.
3. Click **Run Agent**.
4. View the agent's execution plan.
5. Observe the execution log and tool results.
6. Review validation checks and the agent's decision.
7. Explore the research findings and generated report.
8. Download the research report.
9. View previous executions in Research History.

## Example Goals

**Research task:**

```text
Research AI in healthcare.
```

**Calculation task:**

```text
Calculate 10% of 500.
```

**Combined task:**

```text
Research AI in healthcare and calculate 10% of 500.
```

## Failure Recovery Demonstration

The project includes a deliberately induced Web Search timeout test.

The test simulates the following sequence:

1. The first Web Search attempt raises a simulated timeout.
2. The executor catches the exception.
3. The executor retries the search.
4. The second attempt returns three simulated search results.
5. The results pass validation.
6. The decision engine reports `research_successful`.

Run the test using:

```bash
python test_agent_failure.py
```

The test uses mocked search results, so it does not depend on a real search response for the recovery demonstration.

## Limitations

- Search results depend on external search availability.
- Research quality depends on the relevance and accuracy of retrieved sources.
- The calculator supports simple mathematical expressions.
- The current planner uses keyword-based task identification.
- The agent does not use a large language model for autonomous reasoning.

## Future Improvements

- Integrate an LLM-based planning and reasoning system.
- Add more tools and external API integrations.
- Improve source credibility and fact verification.
- Add more comprehensive automated tests.
- Improve handling of ambiguous user goals.

## Conclusion

InsightFlow AI demonstrates a modular agentic system that combines planning, tool orchestration, validation, error recovery, execution history, and structured report generation through an interactive Streamlit application.