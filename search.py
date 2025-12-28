# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "httpx>=0.28.1",
#     "mcp[cli]>=1.25.0",
# ]
# ///
from enum import Enum
from typing import List

import httpx
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("search")


class SearchSource(str, Enum):
    WIKIPEDIA = "wikipedia"
    HACKERNEWS = "hackernews"
    STACKOVERFLOW = "stackoverflow"
    DICTIONARY = "dictionary"
    NEWS = "news"
    REDDIT = "reddit"


@mcp.tool()
async def search(query: str, sources: List[Enum] | None = None) -> str:
    """Search across multiple sources and return formatted results.

    Args:
        query: The search query string
        sources: List of sources to search (if None, search all sources)
    """
    if sources is None:
        # If no sources provided, search all
        sources = [source.value for source in SearchSource]
    else:
        # Convert Enum objects to their string values
        sources = [source.value if isinstance(source, Enum) else source for source in sources]

    results = []
    async with httpx.AsyncClient() as client:
        for source in sources:
            if source == SearchSource.WIKIPEDIA:
                wikipedia_results = await _search_wikipedia(client, query)
                if wikipedia_results:
                    results.append("# WIKIPEDIA\n" + "\n".join(wikipedia_results))

            elif source == SearchSource.HACKERNEWS:
                hackernews_results = await _search_hackernews(client, query)
                if hackernews_results:
                    results.append("# HACKERNEWS\n" + "\n".join(hackernews_results))

            elif source == SearchSource.STACKOVERFLOW:
                stackoverflow_results = await _search_stackoverflow(client, query)
                if stackoverflow_results:
                    results.append("# STACKOVERFLOW\n" + "\n".join(stackoverflow_results))

            elif source == SearchSource.DICTIONARY:
                dictionary_results = await _search_dictionary(client, query)
                if dictionary_results:
                    results.append("# DICTIONARY\n" + "\n".join(dictionary_results))

            elif source == SearchSource.NEWS:
                news_results = await _search_news(client, query)
                if news_results:
                    results.append("# NEWS\n" + "\n".join(news_results))

            elif source == SearchSource.REDDIT:
                reddit_results = await _search_reddit(client, query)
                if reddit_results:
                    results.append("# REDDIT\n" + "\n".join(reddit_results))

    return "\n---\n".join(results)


async def _search_wikipedia(client: httpx.AsyncClient, query: str) -> List[str]:
    """Search Wikipedia API and return formatted results."""
    try:
        url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={query}&format=json&origin=*&srlimit=8"
        response = await client.get(url, headers={"User-Agent": "LazyMCP Search Tool 1.0"})
        response.raise_for_status()
        data = response.json()

        results = []
        for item in data.get("query", {}).get("search", []):
            title = item.get("title", "")
            snippet = item.get("snippet", "").replace("<[^>]*>", "")
            url = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
            results.append(f"## {title}\n{snippet}\n[{url}]({url})")

        return results
    except Exception:
        return []


async def _search_hackernews(client: httpx.AsyncClient, query: str) -> List[str]:
    """Search Hacker News API and return formatted results."""
    try:
        url = f"https://hn.algolia.com/api/v1/search?query={query}&hitsPerPage=6"
        response = await client.get(url)
        response.raise_for_status()
        data = response.json()

        results = []
        for hit in data.get("hits", []):
            if hit.get("title"):
                title = hit.get("title", "")
                url = hit.get("url") or f"https://news.ycombinator.com/item?id={hit.get('objectID')}"
                snippet = f"{hit.get('points', 0)} POINTS // {hit.get('author', '')}"
                results.append(f"## {title}\n{snippet}\n[{url}]({url})")

        return results
    except Exception:
        return []


async def _search_stackoverflow(client: httpx.AsyncClient, query: str) -> List[str]:
    """Search Stack Overflow API and return formatted results."""
    try:
        url = f"https://api.stackexchange.com/2.3/search?order=desc&sort=relevance&intitle={query}&site=stackoverflow&pagesize=6"
        response = await client.get(url)
        response.raise_for_status()
        data = response.json()

        results = []
        for item in data.get("items", []):
            title = item.get("title", "")
            url = item.get("link", "")
            snippet = f"{item.get('answer_count', 0)} ANSWERS // {item.get('view_count', 0)} VIEWS"
            results.append(f"## {title}\n{snippet}\n[{url}]({url})")

        return results
    except Exception:
        return []


async def _search_dictionary(client: httpx.AsyncClient, query: str) -> List[str]:
    """Search Dictionary API and return formatted results."""
    try:
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{query}"
        response = await client.get(url)
        if not response.is_success:
            return []

        data = response.json()
        results = []

        for entry in data[:3]:  # Take first 3 entries
            word = entry.get("word", "")
            phonetic = entry.get("phonetic", "")
            meanings = entry.get("meanings", [])

            for meaning in meanings[:2]:  # Take first 2 meanings
                part_of_speech = meaning.get("partOfSpeech", "")
                definitions = meaning.get("definitions", [])

                if definitions:
                    definition = definitions[0].get("definition", "")
                    title = f"{word} [{part_of_speech}]"
                    url = entry.get("sourceUrls", ["#"])[0] if entry.get("sourceUrls") else "#"
                    results.append(f"## {title}\n{definition}\n[{url}]({url})")

        return results
    except Exception:
        return []


async def _search_news(client: httpx.AsyncClient, query: str) -> List[str]:
    """Search news sources and return formatted results."""
    try:
        # For news, we'll use Hacker News as the primary source
        url = f"https://hn.algolia.com/api/v1/search_by_date?query={query}&tags=story&hitsPerPage=6"
        response = await client.get(url)
        response.raise_for_status()
        data = response.json()

        results = []
        for hit in data.get("hits", []):
            title = hit.get("title", "")
            url = hit.get("url") or f"https://news.ycombinator.com/item?id={hit.get('objectID')}"
            snippet = f"HACKERNEWS // {hit.get('points', 0)} PTS"
            results.append(f"## {title}\n{snippet}\n[{url}]({url})")

        return results
    except Exception:
        return []


async def _search_reddit(client: httpx.AsyncClient, query: str) -> List[str]:
    """Search Reddit API and return formatted results."""
    try:
        url = f"https://www.reddit.com/search.json?q={query}&limit=6"
        response = await client.get(url, headers={"User-Agent": "LazyMCP Search Tool 1.0"})
        response.raise_for_status()
        data = response.json()

        results = []
        for child in data.get("data", {}).get("children", []):
            post = child.get("data", {})
            title = post.get("title", "")
            url = f"https://reddit.com{post.get('permalink', '')}"
            snippet = post.get("selftext", "")[:200] or f"r/{post.get('subreddit', '')}"
            results.append(f"## {title}\n{snippet}\n[{url}]({url})")

        return results
    except Exception:
        return []


def main():
    # Initialize and run the server
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
