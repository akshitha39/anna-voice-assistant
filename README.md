# 🎙️ ANNA — Personalized Intelligent Voice Assistant

> A Python-based personal voice assistant using NLP and Speech Recognition  
> **Published in IJARCS Journal (2022)** · Sreenidhi Institute of Science and Technology

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Published](https://img.shields.io/badge/Published-IJARCS%202022-green.svg)](https://ijarcs.info/index.php/Ijarcs/article/view/6833)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## What is ANNA?

ANNA is a **voice-activated personal assistant** that listens to spoken commands through a microphone and responds both verbally and by performing tasks on the computer — similar to Alexa or Siri, but running locally on your PC.

ANNA can:
- 🔍 Search and read out Wikipedia articles
- ▶️ Play YouTube videos by voice
- 😂 Tell programmer jokes
- 📰 Read top news headlines from Times of India
- 🌤️ Report current weather conditions
- 📸 Take screenshots
- 🕐 Tell the current time
- 🌐 Open Chrome and launch applications

---

## Architecture

```
User Voice Input
      │
      ▼
Speech Recognition Engine (SpeechRecognition + Google API)
      │
      ▼
Processing Unit (main.py — command parser)
      │          │
      ▼          ▼
Command      Text-to-Speech
Library      Engine (pyttsx3)
(modules)
```

**Data Flow:** Speech Acquisition → Pre-processing → Feature Extraction → Decoder (Acoustic + Language + Lexicon Models) → Post-processing → Response

---

## Modules

| File | Purpose | Library |
|------|---------|---------|
| `main.py` | Core loop — listens, parses, dispatches | `pyttsx3`, `speech_recognition` |
| `weather.py` | Fetches temperature & conditions | `requests`, OpenWeatherMap API |
| `joke.py` | Returns random programmer jokes | `pyjokes` |
| `news.py` | Reads top headlines aloud | `requests`, RSS feed |
| `ss.py` | Captures and saves screenshots | `pyautogui` |
| `ytauto.py` | Searches and plays YouTube videos | `pywhatkit` |
| `selenium_web.py` | Searches Wikipedia, opens article in Chrome | `selenium`, `wikipedia` |

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/akshitha39/anna-voice-assistant.git
cd anna-voice-assistant
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API key
```bash
cp .env.example .env
```
Open `.env` and paste your free [OpenWeatherMap API key](https://openweathermap.org/api).

### 5. Run ANNA
```bash
python main.py
```

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| OS | Windows / Linux / macOS | Windows 10+ |
| Python | 3.7+ | 3.9+ |
| RAM | 8 GB DDR4 | 8–16 GB |
| CPU | Any x86-64 | Intel i5 8th gen+ |
| Microphone | Required | — |
| Browser | Google Chrome | Chrome (latest) |

---

## Voice Commands

| Say... | ANNA does... |
|--------|-------------|
| *"What's the time?"* | Speaks current time |
| *"Tell me information"* | Asks topic → searches Wikipedia |
| *"Play a video"* | Asks what to play → opens YouTube |
| *"Tell me a joke"* | Speaks a random programmer joke |
| *"Tell me a fact"* | Shares a random fact |
| *"What's the news?"* | Reads top 5 headlines |
| *"What's the weather?"* | Reports current weather |
| *"Take a screenshot"* | Captures and saves screen |
| *"Open Chrome"* | Launches Google Chrome |
| *"Who made you?"* | Responds with creator info |
| *"Exit"* / *"Quit"* | Closes ANNA |

---

## Test Results

| Test | Expected Output | Result |
|------|----------------|--------|
| Run terminal | Loads ANNA | ✅ PASS |
| Import libraries | No import errors | ✅ PASS |
| Open Chrome | Launches successfully | ✅ PASS |
| Open YouTube | Navigates to YouTube | ✅ PASS |
| Tell a joke | Speaks a joke | ✅ PASS |
| Take a screenshot | Saves image file | ✅ PASS |
| Weather forecast | Speaks temperature | ✅ PASS |
| Current time | Speaks time | ✅ PASS |
| Read news | Reads 5 headlines | ✅ PASS |
| Find file on PC | — | ❌ Not supported |
| Work offline | — | ❌ Requires internet |

---

## Publication

This project was published in the **International Journal of Advanced Research in Computer Science (IJARCS)**:

> P. Akshitha, R. Sushma Sai, M. Bhavani — *"Intelligent Voice Assistant ANNA Using Python"*, IJARCS, 2022  
> 🔗 [Read the paper](https://ijarcs.info/index.php/Ijarcs/article/view/6833)

---

## Authors

| Name | Roll Number |
|------|------------|
| R. Sushma Sai | 18311A12A3 |
| P. Akshitha | 18311A12A0 |
| M. Bhavani | 18311A1285 |

**Guide:** Mrs. N. Sreevidya, Assistant Professor (Ph.D)  
**Institution:** Sreenidhi Institute of Science and Technology, Hyderabad

---

## Future Scope

- 📱 Connect to mobile devices and smartwatches
- 📚 Read audiobooks aloud
- 🤝 Schedule and join Google Meet automatically
- 🗣️ More human-like voice synthesis
- 🌍 Multi-language support
