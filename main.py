"""
ANNA - Personalized Intelligent Voice Assistant
================================================
A Python-based voice assistant using NLP and Speech Recognition.

Features:
    - Speech recognition via microphone
    - Text-to-speech responses
    - Wikipedia search
    - YouTube video playback
    - Jokes, random facts, and news
    - Weather forecast (asks for your city!)
    - Screenshot capture
    - Time reporting
    - Chrome and app launching
    - Greetings, motivational quotes, stories

Authors: R. Sushma Sai, P. Akshitha, M. Bhavani
Institution: Sreenidhi Institute of Science and Technology
Published: IJARCS Journal (2022)
"""

import pyttsx3 as p
import speech_recognition as sr
import datetime as dt
import webbrowser
import pyautogui
import subprocess
import requests
import random

from selenium_web import *
from ytauto import *
from joke import *
from news import *
from ss import *
from randfacts import get_fact


# ──────────────────────────────────────────────
# Engine Initialization
# ──────────────────────────────────────────────

engine = p.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)   # 0 = Male, 1 = Female
engine.setProperty('rate', 160)

WEATHER_API_KEY = "5ea98a436358ceac6cf628be2102c9ed"


def speak(text: str) -> None:
    """Convert text to speech and speak it aloud."""
    engine.say(text)
    engine.runAndWait()


# ──────────────────────────────────────────────
# Greeting
# ──────────────────────────────────────────────

def wish_me() -> None:
    """Greet the user based on the current time of day."""
    hour = dt.datetime.now().hour
    if 0 <= hour < 12:
        speak("Hello, Good Morning! I am Anna, your personal voice assistant.")
        print("Hello, Good Morning!")
    elif 12 <= hour < 18:
        speak("Hello, Good Afternoon! I am Anna, your personal voice assistant.")
        print("Hello, Good Afternoon!")
    else:
        speak("Hello, Good Evening! I am Anna, your personal voice assistant.")
        print("Hello, Good Evening!")


# ──────────────────────────────────────────────
# Speech Input
# ──────────────────────────────────────────────

def take_command() -> str:
    """Listen to microphone input and convert speech to text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.energy_threshold = 10000
        r.adjust_for_ambient_noise(source, 1.2)
        print("Listening...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Could you repeat?")
        return ""
    except sr.RequestError:
        speak("Sorry, my speech service is unavailable right now.")
        return ""


def listen_once() -> str:
    """Listen for a single response (used for follow-up questions)."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.energy_threshold = 10000
        r.adjust_for_ambient_noise(source, 1.2)
        print("Listening...")
        audio = r.listen(source)
    try:
        return r.recognize_google(audio).lower()
    except:
        return ""


# ──────────────────────────────────────────────
# Weather
# ──────────────────────────────────────────────

def get_weather(city: str) -> str:
    """Fetch weather for a given city using OpenWeatherMap."""
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url, timeout=5).json()
        if response.get("main"):
            temperature = response["main"]["temp"]
            description = response["weather"][0]["description"]
            return f"The temperature in {city} is {temperature} degree celsius with {description}"
        else:
            return f"Sorry, I could not find weather for {city}. Please try again."
    except Exception as e:
        return "Sorry, I could not fetch the weather right now."


# ──────────────────────────────────────────────
# Main Loop
# ──────────────────────────────────────────────

def main():
    """Run the ANNA voice assistant main loop."""
    speak("How are you? Say a command and I will help you!")

    while True:
        text2 = take_command()

        if not text2:
            continue

        # ── Greetings ─────────────────────────────
        if "hello" in text2 or "hi" in text2 or "hey" in text2:
            speak("Hello! How can I help you today?")
            print("Hello! How can I help you today?")

        elif "how are you" in text2:
            speak("I am doing great! Thank you for asking. How can I help you?")

        elif "what is your name" in text2 or "your name" in text2:
            speak("My name is Anna, your personal voice assistant!")

        elif "thank you" in text2 or "thanks" in text2:
            speak("You are welcome! Is there anything else I can help you with?")

        elif "good morning" in text2:
            speak("Good morning! Hope you have a wonderful day ahead!")

        elif "good night" in text2:
            speak("Good night! Sleep well and sweet dreams!")

        elif "bye" in text2 or "goodbye" in text2:
            speak("Goodbye! Have a wonderful day!")
            print("Goodbye!")
            break

        # ── Motivational Quotes ───────────────────
        elif "motivate" in text2 or "motivation" in text2 or "inspire" in text2 or "quote" in text2:
            quotes = [
                "Believe you can and you are halfway there!",
                "Every day is a new beginning. Take a deep breath and start again.",
                "You are stronger than you think!",
                "Hard work beats talent when talent does not work hard.",
                "Do not watch the clock. Do what it does. Keep going!",
                "The secret of getting ahead is getting started.",
                "You are capable of amazing things!",
                "Dream big and dare to fail.",
            ]
            quote = random.choice(quotes)
            speak(quote)
            print(quote)

        elif "compliment" in text2 or "say something nice" in text2:
            compliments = [
                "You are doing an amazing job!",
                "You are one of a kind!",
                "You bring out the best in every situation.",
                "You are incredibly talented!",
                "Keep going, you are doing great!",
            ]
            compliment = random.choice(compliments)
            speak(compliment)
            print(compliment)

        # ── Stories ───────────────────────────────
        elif "story" in text2:
            stories = [
                "Once upon a time, a little girl named Anna discovered she could talk to computers. "
                "She worked hard every day, and one day she built her own voice assistant. "
                "The end. And that girl is you!",
                "A young programmer stayed up all night debugging her code. "
                "At sunrise, it finally worked. She smiled and said, worth it. "
                "Hard work always pays off!",
                "Once there was a student who was afraid to share her project. "
                "She took a deep breath, presented it, and everyone loved it. "
                "Courage always leads to great things!",
            ]
            story = random.choice(stories)
            speak(story)
            print(story)

        # ── Identity ──────────────────────────────
        elif "who made you" in text2 or "who created you" in text2:
            speak("I was built by Team 21 at Sreenidhi Institute of Science and Technology.")

        elif "who are you" in text2 or "what can you do" in text2:
            speak(
                "I am Anna version 1, your personal assistant. "
                "I can tell jokes, read news, check weather, play YouTube videos, "
                "search Wikipedia, take screenshots, open apps, tell stories, "
                "give motivational quotes, and much more!"
            )

        # ── Time ─────────────────────────────────
        elif "time" in text2:
            str_time = dt.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {str_time}")
            print(f"The time is {str_time}")

        # ── Date ──────────────────────────────────
        elif "date" in text2:
            str_date = dt.datetime.now().strftime("%B %d, %Y")
            speak(f"Today is {str_date}")
            print(f"Today is {str_date}")

        # ── Wikipedia ────────────────────────────
        elif "information" in text2 or "wikipedia" in text2:
            speak("You need information related to which topic?")
            infor = listen_once()
            if infor:
                print(f"Searching {infor} in Wikipedia")
                speak(f"Searching {infor} in Wikipedia")
                assit = infow()
                assit.get_info(infor)

        # ── YouTube ───────────────────────────────
        elif "play" in text2:
            speak("What do you want me to play?")
            vid = listen_once()
            if vid:
                print(f"Playing {vid} in YouTube")
                speak(f"Playing {vid} in YouTube")
                assist = music()
                assist.play(vid)

        # ── Jokes ─────────────────────────────────
        elif "joke" in text2:
            speak("Be ready for some chuckles!")
            arr = joke()
            print(arr)
            speak(arr)

        # ── Random Facts ──────────────────────────
        elif "fact" in text2:
            speak("Here is a random fact for you!")
            arr = get_fact()
            print(arr)
            speak(arr)

        # ── News ──────────────────────────────────
        elif "news" in text2:
            speak("Sure, now I will read out the news for you.")
            arr = news()
            for headline in arr:
                print(headline)
                speak(headline)

        # ── Weather ───────────────────────────────
        elif "weather" in text2:
            speak("Sure! Which city do you want the weather for?")
            city = listen_once()
            if city:
                print(f"Getting weather for {city}")
                speak(f"Getting weather for {city}")
                result = get_weather(city)
                speak(result)
                print(result)
            else:
                speak("Sorry, I could not hear the city name. Please try again.")

        # ── Screenshot ────────────────────────────
        elif "screenshot" in text2 or "screen shot" in text2:
            speak("Screenshot taken!")
            print("Screenshot taken!")
            ec = screenshot()
            ec.capture(0, "robo camera", "img.jpg")

        # ── Open Apps ─────────────────────────────
        elif "notepad" in text2:
            speak("Opening Notepad!")
            subprocess.Popen("notepad.exe")

        elif "calculator" in text2:
            speak("Opening Calculator!")
            subprocess.Popen("calc.exe")

        elif "paint" in text2:
            speak("Opening Paint!")
            subprocess.Popen("mspaint.exe")

        elif "chrome" in text2:
            speak("Opening Google Chrome!")
            subprocess.Popen("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

        # ── Exit ──────────────────────────────────
        elif "exit" in text2 or "quit" in text2 or "stop" in text2:
            speak("Goodbye! Have a great day!")
            print("Goodbye!")
            break

        else:
            speak("I am sorry, I did not understand that. Please try again.")


if __name__ == "__main__":
    wish_me()
    main()
