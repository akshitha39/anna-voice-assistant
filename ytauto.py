"""
ytauto.py — YouTube Playback Module for ANNA
=============================================
Searches for and plays a YouTube video in Google Chrome
using the pywhatkit library.

Usage:
    from ytauto import music
    player = music()
    player.play("shape of you ed sheeran")
"""

import pywhatkit


class music:
    """Handles YouTube video search and playback for ANNA."""

    def play(self, query: str) -> None:
        """Search for a video on YouTube and play it in the browser.

        Uses pywhatkit to open the top YouTube result for the query
        in the default web browser after a short delay.

        Args:
            query: The search term for the YouTube video
                   (e.g. 'Stranger Things trailer').
        """
        try:
            print(f"[YouTube] Searching for: {query}")
            pywhatkit.playonyt(query)
        except Exception as e:
            print(f"[YouTube] Error playing video: {e}")
            import webbrowser
            search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            webbrowser.open(search_url)


if __name__ == "__main__":
    player = music()
    player.play("Python tutorial for beginners")
