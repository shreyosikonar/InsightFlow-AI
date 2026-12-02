import re


def analyze_results(goal, search_results):
    """
    Filters, ranks and organizes search results
    according to the user's research goal.
    """

    if not search_results:
        return {
            "goal": goal,
            "total_sources": 0,
            "findings": [],
            "report": "No information was collected."
        }

    # Extract meaningful words from the goal
    goal_words = set(
        re.findall(r"\b[a-zA-Z]{4,}\b", goal.lower())
    )

    # Remove common words
    stop_words = {
        "research", "about", "find", "identify",
        "analyze", "analysis", "summarize",
        "summary", "latest", "important",
        "information", "developments", "prepare",
        "their", "which", "what", "that",
        "with", "from", "into", "this", "five"
    }

    keywords = goal_words - stop_words

    # Remove duplicate results
    unique_results = []
    seen_urls = set()

    for item in search_results:

        url = item.get("url", "").strip()

        if url and url not in seen_urls:
            seen_urls.add(url)
            unique_results.append(item)

    # Rank results based on goal keyword relevance
    ranked_results = []

    for item in unique_results:

        text = (
            item.get("title", "") + " " +
            item.get("snippet", "")
        ).lower()

        score = sum(
            1 for keyword in keywords
            if keyword in text
        )

        ranked_results.append({
            "title": item.get("title", "Untitled"),
            "url": item.get("url", ""),
            "snippet": item.get("snippet", ""),
            "relevance_score": score
        })

    ranked_results.sort(
        key=lambda item: item["relevance_score"],
        reverse=True
    )

    # Keep the most relevant findings
    findings = ranked_results[:5]

    # Generate structured report
    report_lines = []

    report_lines.append("# Research Report")
    report_lines.append("")
    report_lines.append(f"Research Goal: {goal}")
    report_lines.append("")
    report_lines.append(
        f"Sources collected: {len(unique_results)}"
    )
    report_lines.append(f"Relevant sources selected: {len(findings)}")
    report_lines.append("")
    report_lines.append("## Key Findings")
    report_lines.append("")

    for index, item in enumerate(findings, start=1):

        report_lines.append(
            f"{index}. {item['title']}"
        )

        if item["snippet"]:
            report_lines.append(item["snippet"])

        if item["url"]:
            report_lines.append(
                f"Source: {item['url']}"
            )

        report_lines.append("")

    return {
        "goal": goal,
        "total_sources": len(unique_results),
        "findings": findings,
        "report": "\n".join(report_lines)
    }