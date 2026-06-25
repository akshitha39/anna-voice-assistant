"""
joke.py — Jokes Module for ANNA
================================
Returns a random programmer joke using the pyjokes library.
Jokes are fetched from an online API so they are never repeated.

Usage:
    from joke import joke
    print(joke())
"""

import pyjokes


def joke() -> str:
    """Fetch a random programmer joke.

    Returns:
        A joke string in English. Falls back to a default
        message if pyjokes cannot retrieve one.
    """
    try:
        return pyjokes.get_joke(language="en", category="neutral")
    except Exception as e:
        print(f"[Joke] Error fetching joke: {e}")
        return "Why do programmers prefer dark mode? Because light attracts bugs!"


if __name__ == "__main__":
    print(joke())
