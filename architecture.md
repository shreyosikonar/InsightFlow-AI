
# InsightFlow AI — System Architecture

```mermaid
flowchart TD
    A["User: Natural Language Goal"] --> B["Streamlit Interface: app.py"]
    B --> C["Agent Executor: executor.py"]
    C --> D["Planner: planner.py"]
    D --> E{"Task Type"}

    E --> F["Web Search Tool"]
    E --> G["Calculator Tool"]

    F --> H["Retry on Failure"]
    H --> I["Validator: validator.py"]
    G --> I

    I --> J["Decision Engine: decision.py"]
    J --> K["Analyzer: analyzer.py"]
    K --> L["Memory: memory.py"]
    L --> M["Structured Report and Results"]

    M --> B
```
