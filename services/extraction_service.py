import os
import requests

from dotenv import load_dotenv

load_dotenv()

TAVILY_EXTRACT_URL = "https://api.tavily.com/extract"


def extract_web_content(urls):

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError(
            "TAVILY_API_KEY is missing. Check your .env file."
        )

    if not urls:
        raise ValueError("No website URLs were provided.")

    # Tavily supports up to 20 URLs per extraction request.
    valid_urls = [
        url for url in urls[:5]
        if isinstance(url, str) and url.startswith(("http://", "https://"))
    ]

    if not valid_urls:
        raise ValueError("No valid website URLs found.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "urls": valid_urls,
        "extract_depth": "basic",
        "format": "markdown",
        "timeout": 30
    }

    try:
        response = requests.post(
            TAVILY_EXTRACT_URL,
            headers=headers,
            json=payload,
            timeout=45
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        raise Exception("Website extraction timed out.")

    except requests.exceptions.RequestException as error:
        raise Exception(
            f"Website content extraction failed: {error}"
        )