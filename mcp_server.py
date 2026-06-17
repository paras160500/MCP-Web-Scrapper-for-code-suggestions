# Create AI Web Scraping

#-------------------------------------------------------
# Step 1 :- Search WEB
#-------------------------------------------------------

import http.client
import json, os 
from dotenv import load_dotenv
import httpx
import asyncio
from utils import clean_html_to_text
from fastmcp import FastMCP


load_dotenv()
serper_api = os.getenv("SERPER_API_KEY")
SERPER_URL = "https://google.serper.dev/search"

mcp = FastMCP("docs")

async def search_web(query : str) -> dict | None:

    payload = json.dumps({"q" : query , "num" : 2})
    headers = {
        'X-API-KEY' : serper_api,
        'Content-Type' : 'application/json'
    }
    async with httpx.AsyncClient() as client:
        response = await client.post(
            SERPER_URL , headers = headers , data = payload , timeout = 30.0
        )
        response.raise_for_status()  # For raising error if the 404 or some like that error code generated
        return response.json()


# res = asyncio.run(search_web(query))
# print(res)


#-------------------------------------------------------
# Step 2 :- Open Official document only
#-------------------------------------------------------

async def fetch_url(url : str):
    async with httpx.AsyncClient() as client:
        # Fetch Data
        response = await client.get(url , timeout=30.0)
        # Clean data
        cleaned_response = clean_html_to_text(response.text)
        # Returning the data
        return cleaned_response



#-------------------------------------------------------
# Step 3 :- Read documents and write code accordingly
#-------------------------------------------------------

docs_urls = {
    "langchain": "python.langchain.com/docs",
    "llama-index": "docs.llamaindex.ai/en/stable",
    "openai": "platform.openai.com/docs",
    "uv": "docs.astral.sh/uv",
}

@mcp.tool()
async def get_docs(query : str , library : str):
    """
    Search the latest docs for a given query and library.
    Supports langchain, openai, llama-index and uv.

    Args:
        query: The query to search for (e.g. "Publish a package with UV")
        library: The library to search in (e.g. "uv")

    Returns:
        Summarized text from the docs with source links.
    """

    if library not in docs_urls:
        raise ValueError(f"Library {library} not supported by this tool.")
    
    query = f"site:{docs_urls[library]} {query}"

    results = await search_web(query)
    print("Printing Result")
    print(results)

    if not results.get("organic"):
        # fallback: try without site restriction
        fallback_results = await search_web(query.replace(f"site:{docs_urls[library]} ", ""))
        if fallback_results.get("organic"):
            return "\n\n".join([f"SOURCE: {r['link']}\n{await fetch_url(r['link'])}" 
                                for r in fallback_results['organic']])
        return "No official docs found. Try broadening the query."


    if len(results["organic"]) == 0:
        return "No Result found"
    
    text_parts = []

    for result in results['organic']:
        link = result.get("link" , "")
        raw = await fetch_url(link)
        if raw:
            labeled = f"SOURCE: {link}\n{raw}"
            text_parts.append(labeled)
    return "\n\n".join(text_parts)


def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()