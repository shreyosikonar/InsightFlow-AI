
import streamlit as st

from agent.executor import execute_goal
from agent.memory import get_history


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #172554, #2563eb);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #4f46e5);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: 600;
}

div.stButton > button:hover {
    color: white;
    border: 1px solid #2563eb;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 InsightFlow AI")

    st.caption("Autonomous Research Agent")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Choose a section",
        [
            "Dashboard",
            "Research History",
            "About Project"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Available Tools")

    st.success("🌐 Web Search")

    st.success("🧮 Calculator")

    st.info("🔄 Automatic Retry")

    st.divider()

    st.caption("Built with Python and Streamlit")


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>InsightFlow AI</h1>
        <p>
            Your intelligent autonomous research and
            decision-making assistant.
        </p>
        <p>
            Plan • Research • Calculate • Validate • Report
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">🎯 Define Your Goal</div>',
        unsafe_allow_html=True
    )

    user_goal = st.text_area(
        "What should the AI agent accomplish?",
        placeholder=(
            "Example: Research AI in healthcare "
            "and summarize the latest developments."
        ),
        height=120,
        label_visibility="collapsed"
    )

    run_button = st.button(
        "🚀 Run InsightFlow Agent",
        use_container_width=True
    )

    if run_button:

        if not user_goal.strip():

            st.warning("Please enter a goal first.")

        else:

            try:

                with st.spinner(
                    "🤖 Agent is planning and executing your goal..."
                ):

                    result = execute_goal(user_goal)

                st.session_state["last_result"] = result

                st.success("Agent execution completed!")

            except Exception as error:

                st.error(f"An error occurred: {error}")


    # ======================================
    # DISPLAY RESULTS
    # ======================================

    result = st.session_state.get("last_result")

    if result:

        analysis = result.get("analysis", {})

        search_results = result.get("search_results", [])

        tool_results = result.get("tool_results", [])

        execution_log = result.get("execution_log", [])

        validation = result.get("validation", {})

        decision = result.get("decision", {})

        total_sources = len(search_results)

        total_steps = len(execution_log)

        successful_tools = sum(
            1 for tool in tool_results
            if tool.get("success")
        )

        st.divider()

        st.markdown("## 📊 Execution Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Sources Collected",
            total_sources
        )

        col2.metric(
            "Execution Steps",
            total_steps
        )

        col3.metric(
            "Successful Tools",
            successful_tools
        )

        col4.metric(
            "Validation",
            "Passed" if validation.get("valid") else "Check"
        )

        st.divider()

        st.markdown("## 📌 Agent Results")

        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🧠 Planning",
            "⚙️ Execution",
            "🌐 Sources",
            "📊 Analysis",
            "📄 Final Report"
        ])


        # ----------------------------------
        # TAB 1: PLANNING
        # ----------------------------------

        with tab1:

            st.markdown("### Agent Execution Plan")

            st.write("**User Goal:**")

            st.info(result.get("goal", ""))

            for index, task in enumerate(
                result.get("plan", []),
                start=1
            ):

                st.markdown(
                    f"**Step {index}:** {task}"
                )


        # ----------------------------------
        # TAB 2: EXECUTION
        # ----------------------------------

        with tab2:

            st.markdown("### Execution Log")

            for log in execution_log:

                with st.expander(
                    f"Step {log.get('step')}: "
                    f"{log.get('task')}"
                ):

                    st.write(
                        "Status:",
                        log.get("status", "unknown")
                    )

                    if "tool" in log:

                        st.write(
                            "Tool:",
                            log["tool"]
                        )

                    if "attempts_used" in log:

                        st.write(
                            "Attempts used:",
                            log["attempts_used"]
                        )

                    if "error" in log:

                        st.warning(
                            f"Previous error: {log['error']}"
                        )

                    if "result" in log:

                        st.write(
                            "Result:",
                            log["result"]
                        )

            st.markdown("### Tool Results")

            for tool in tool_results:

                st.write(
                    f"**{tool.get('tool', 'Unknown Tool')}**"
                )

                st.json(tool)


        # ----------------------------------
        # TAB 3: WEB SEARCH SOURCES
        # ----------------------------------

        with tab3:

            st.markdown("### Collected Sources")

            if search_results:

                for index, item in enumerate(
                    search_results,
                    start=1
                ):

                    with st.expander(
                        f"{index}. {item.get('title', 'Untitled')}"
                    ):

                        st.write(
                            item.get("snippet", "")
                        )

                        url = item.get("url", "")

                        if url:

                            st.markdown(
                                f"[🔗 Open Source]({url})"
                            )

            else:

                st.info(
                    "No web search sources were collected "
                    "for this task."
                )


        # ----------------------------------
        # TAB 4: ANALYSIS AND VALIDATION
        # ----------------------------------

        with tab4:

            st.markdown("### Research Analysis")

            findings = analysis.get("findings", [])

            if findings:

                for index, finding in enumerate(
                    findings,
                    start=1
                ):

                    st.markdown(
                        f"**{index}. {finding.get('title', 'Finding')}**"
                    )

                    st.write(
                        finding.get("snippet", "")
                    )

                    st.caption(
                        "Relevance Score: "
                        f"{finding.get('relevance_score', 'N/A')}"
                    )

                    st.divider()

            else:

                st.info(
                    "No research findings available "
                    "for this execution."
                )


            st.markdown("### Result Validation")

            if validation.get("valid", False):

                st.success("All validation checks passed!")

            else:

                st.warning("Some validation checks failed.")

            st.write(
                validation.get(
                    "message",
                    "Validation status unavailable."
                )
            )

            for name, status in validation.get(
                "checks", {}
            ).items():

                if status:

                    st.success(
                        f"✓ {name.replace('_', ' ').title()}"
                    )

                else:

                    st.error(
                        f"✗ {name.replace('_', ' ').title()}"
                    )


            st.markdown("### Agent Decision")

            decision_status = decision.get(
                "decision",
                "unknown"
            )

            st.write(
                "**Decision:**",
                decision_status.replace("_", " ").title()
            )

            st.write(
                "**Reason:**",
                decision.get("reason", "No reason provided.")
            )


        # ----------------------------------
        # TAB 5: FINAL REPORT
        # ----------------------------------

        with tab5:

            st.markdown("### 📄 Generated Report")

            report = analysis.get("report", "")

            if report:

                st.markdown(report)

                st.download_button(
                    label="⬇️ Download Research Report",
                    data=report,
                    file_name="insightflow_research_report.md",
                    mime="text/markdown",
                    use_container_width=True
                )

            else:

                st.info(
                    "No research report was generated."
                )


# ==========================================
# RESEARCH HISTORY
# ==========================================

elif page == "Research History":

    st.title("📚 Research History")

    history = get_history()

    if history:

        st.metric(
            "Total Previous Executions",
            len(history)
        )

        for index, record in enumerate(
            reversed(history),
            start=1
        ):

            goal = record.get(
                "goal",
                "Unknown goal"
            )

            timestamp = record.get(
                "timestamp",
                "Unknown date"
            )

            sources = record.get(
                "sources_collected",
                0
            )

            decision_data = record.get(
                "decision",
                {}
            )

            if isinstance(decision_data, dict):

                decision_status = decision_data.get(
                    "decision",
                    "Unknown"
                )

            else:

                decision_status = str(decision_data)

            with st.expander(
                f"Research {index}: {goal}"
            ):

                st.write("**Goal:**", goal)

                st.write("**Execution Time:**", timestamp)

                st.write("**Sources Collected:**", sources)

                st.write("**Decision:**", decision_status)

    else:

        st.info("No previous executions available.")


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.title("ℹ️ About InsightFlow AI")

    st.write(
        """
        InsightFlow AI is an autonomous research and
        decision-making agent developed using Python
        and Streamlit.

        It accepts natural-language goals, creates
        execution plans, invokes tools, validates results,
        handles failures through retries, and generates
        structured reports.
        """
    )

    st.markdown("### Core Components")

    st.markdown("""
    - **Planner:** Breaks user goals into smaller tasks.
    - **Executor:** Coordinates agent execution.
    - **Web Search:** Collects online information.
    - **Calculator:** Performs mathematical calculations.
    - **Validator:** Checks execution results.
    - **Decision Engine:** Determines task outcomes.
    - **Analyzer:** Organizes and ranks findings.
    - **Memory:** Stores previous executions.
    """)

    st.markdown("### Technology Stack")

    st.write(
        "Python | Streamlit | DDGS | JSON | AST"
    )

    st.caption(
        "InsightFlow AI — Autonomous Research & Decision-Making Agent"
    )
