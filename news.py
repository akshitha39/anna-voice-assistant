"""
news.py — News Module for ANNA
================================
Fetches top headlines from the Times of India RSS feed
and returns them as a list of strings for ANNA to read aloud.

Usage:
    from news import news
    headlines = news()
    for h in headlines:
        print(h)
"""

import webbrowser
import xml.etree.ElementTree as ET
import requests

TOI_RSS_URL = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"
MAX_HEADLINES = 5


def news() -> list:
    """Fetch the latest top headlines from Times of India.

    Parses the RSS feed and returns up to MAX_HEADLINES titles.
    Falls back to opening the website in Chrome if parsing fails.

    Returns:
        A list of headline strings.
    """
    try:
        response = requests.get(TOI_RSS_URL, timeout=5)
        response.raise_for_status()
        root = ET.fromstring(response.content)
        headlines = []
        for item in root.iter("item"):
            title = item.find("title")
            if title is not None and title.text:
                headlines.append(title.text.strip())
            if len(headlines) >= MAX_HEADLINES:
                break
        if headlines:
            return headlines
    except Exception as e:
        print(f"[News] Could not fetch RSS feed: {e}")

    # Fallback: open Times of India in the browser
    webbrowser.open("https://timesofindia.indiatimes.com/")
    return ["Opening Times of India in your browser for the latest news."]


if __name__ == "__main__":
    for headline in news():
        print(headline)
