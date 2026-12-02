
from ddgs import DDGS
from urllib.parse import urlparse
import re
import time



def clean_url(url):
    """Extract the destination URL from Markdown-formatted text."""
    if not url:
        return ""

    url = url.strip()

    # Find the last Markdown link destination
    matches = re.findall(r"\]\((https?://[^)]+)\)", url)

    if matches:
        return matches[-1].strip()

    # Fallback: extract a plain URL
    matches = re.findall(r"https?://[^\s\]\)]+", url)

    if matches:
        return matches[-1].strip()

    return ""



def is_ad_url(url):
    """Identify common advertising and tracking URLs."""
    parsed = urlparse(url.lower())
    domain = parsed.netloc.replace("www.", "")

    blocked_domains = {
        "doubleclick.net",
        "googleadservices.com"
    }

    if domain in blocked_domains:
        return True

    if domain == "bing.com" and parsed.path.startswith("/aclick"):
        return True

    return False


def search_web(query, max_results=5):
    """
    Search the web with retries.
    Cleans URLs and filters advertising links.
    """

    search_queries = [
        query,
        f"{query} latest information",
        f"{query} news and developments"
    ]

    last_error = None

    for search_query in search_queries:
        try:
            print(f"Searching: {search_query}")

            with DDGS(timeout=10) as ddgs:
                results = list(
                    ddgs.text(
                        search_query,
                        max_results=max_results
                    )
                )

            search_results = []

            for result in results:
                url = clean_url(result.get("href", ""))

                if not url or is_ad_url(url):
                    continue

                search_results.append({
                    "title": result.get("title", "No title"),
                    "url": url,
                    "snippet": result.get("body", "")
                })

            if search_results:
                print(
                    f"Successfully collected "
                    f"{len(search_results)} clean results."
                )
                return search_results

            print("No usable results found.")

        except Exception as error:
            last_error = str(error)
            print(f"Search attempt failed: {last_error}")

        time.sleep(1)

    return {
        "success": False,
        "error": f"All search attempts failed. Last error: {last_error}",
        "query": query
    }
