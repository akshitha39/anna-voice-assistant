"""
selenium_web.py — Wikipedia Search Module for ANNA
====================================================
Fetches a summary from Wikipedia for a given topic
and opens the full article in Google Chrome via Selenium.

Usage:
    from selenium_web import infow
    assistant = infow()
    assistant.get_info("artificial intelligence")
"""

import wikipedia
import webbrowser
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class infow:
    """Handles Wikipedia search and browser display for ANNA."""

    def get_info(self, topic: str) -> str:
        """Fetch a Wikipedia summary and open the article in Chrome.

        Retrieves a 2-sentence summary of the topic using the
        wikipedia library, speaks it, and opens the full article
        in a Chrome browser window via Selenium.

        Args:
            topic: The subject to search on Wikipedia
                   (e.g. 'machine learning').

        Returns:
            The summary string, or an error message if not found.
        """
        try:
            summary = wikipedia.summary(topic, sentences=2)
            print(f"[Wikipedia] {summary}")

            # Open article in Chrome
            page = wikipedia.page(topic)
            options = Options()
            options.add_experimental_option("detach", True)
            driver = webdriver.Chrome(options=options)
            driver.get(page.url)

            return summary

        except wikipedia.exceptions.DisambiguationError as e:
            msg = f"Multiple results found for '{topic}'. Please be more specific."
            print(f"[Wikipedia] {msg}\nOptions: {e.options[:5]}")
            return msg

        except wikipedia.exceptions.PageError:
            msg = f"No Wikipedia page found for '{topic}'."
            print(f"[Wikipedia] {msg}")
            webbrowser.open(f"https://en.wikipedia.org/wiki/Special:Search?search={topic}")
            return msg

        except Exception as e:
            print(f"[Wikipedia] Unexpected error: {e}")
            return "Sorry, I could not retrieve that information."


if __name__ == "__main__":
    assistant = infow()
    result = assistant.get_info("Python programming language")
    print(result)
