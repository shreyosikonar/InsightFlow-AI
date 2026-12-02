from tools.web_search import search_web


query = "Latest Artificial Intelligence trends"

results = search_web(query, max_results=5)

print("\n===== WEB SEARCH RESULTS =====\n")

if isinstance(results, dict) and results.get("error"):

    print("Search failed:")
    print(results["error"])

else:

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Summary:", result["snippet"])