import os
import requests
from crewai.tools import tool


@tool("Tavily Educational Web Search")
def tavily_educational_search(query: str) -> str:
    """Search the web for educational information. Returns titles, URLs and concise snippets. Requires optional TAVILY_API_KEY."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return (
            "Web search is not configured because TAVILY_API_KEY is missing. "
            "Do not claim that live web research was performed. Continue with general "
            "knowledge and tell the student to verify official requirements."
        )
    try:
        response = requests.post(
            "https://api.tavily.com/search",
            json={
                "api_key": api_key,
                "query": query,
                "search_depth": "advanced",
                "max_results": 6,
                "include_answer": False,
            },
            timeout=25,
        )
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        if not results:
            return "No search results were returned. Do not invent sources."
        lines = []
        for item in results:
            lines.append(
                f"Title: {item.get('title', 'Untitled')}\n"
                f"URL: {item.get('url', '')}\n"
                f"Snippet: {item.get('content', '')[:900]}"
            )
        return "\n\n".join(lines)
    except requests.RequestException as exc:
        return f"Web search failed: {exc}. Do not claim that live research was completed."


@tool("Educational Research Organizer")
def educational_research_organizer(research_text: str) -> str:
    """Organize supplied research into key findings, official-source checks, useful URLs and unresolved questions."""
    text = (research_text or "").strip()
    if not text:
        return "No research content was supplied. Ask for a topic or source material."
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    urls = [line for line in lines if "http://" in line or "https://" in line]
    return (
        "RESEARCH ORGANIZATION\n"
        f"Source entries supplied: {len(lines)}\n"
        f"URL entries found: {len(urls)}\n\n"
        "Key material (preserve factual wording and verify claims):\n"
        + "\n".join(f"- {line[:500]}" for line in lines[:18])
        + "\n\nURLs found:\n"
        + ("\n".join(f"- {url}" for url in urls[:12]) if urls else "- No URLs found in supplied material.")
        + "\n\nVerification reminder: identify official sources separately from secondary sources."
    )
