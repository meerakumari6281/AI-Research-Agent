import os
import requests

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

TAVILY_API_URL = "https://api.tavily.com/search"


def search_web(query, max_results=5):

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError(
            "TAVILY_API_KEY is missing. "
            "Please check your .env file."
        )

    if not query or not query.strip():
        raise ValueError("Please enter a research topic.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "query": query.strip(),
        "search_depth": "basic",
        "max_results": max_results,
        "include_answer": True
    }

    try:
        response = requests.post(
            TAVILY_API_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        raise Exception("Search request timed out.")

    except requests.exceptions.RequestException as error:
        raise Exception(f"Web search failed: {error}")