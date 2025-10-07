# modules/web_search.py
from serpapi import GoogleSearch

# ===============================
# Config - Set your SerpAPI key here
# ===============================
SERPAPI_KEY = "a131261e0662b8578c81a7796f63d3c8512a6fc6ede05bbbb6a6f2b529a38ccc"  # Replace with your actual key

def search_web(query, max_results=5):
    """
    Perform a web search for the given query using SerpAPI.
    Returns combined text snippets from the top results.
    """
    params = {
        "q": query,
        "num": max_results,
        "api_key": SERPAPI_KEY
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()

        snippets = []
        if "organic_results" in results:
            for page in results["organic_results"]:
                title = page.get("title", "")
                snippet = page.get("snippet", "")
                link = page.get("link", "")
                snippets.append(f"{title}. {snippet} ({link})")

        return "\n".join(snippets)

    except Exception as e:
        print(f"⚠️ Web search error for query '{query}': {e}")
        return ""

# ===============================
# Optional: Test search
# ===============================
if __name__ == "__main__":
    test_query = "Artificial Intelligence in business"
    print("🔍 Performing test search...")
    print(search_web(test_query, max_results=3))
