# AI Voice Assistant

## Project Overview

AI Voice Assistant is a Python-based application that listens to voice commands, converts speech into text, processes the command, and performs actions such as opening websites or telling the current time.

The assistant demonstrates how speech recognition and text-to-speech systems can be integrated to create an interactive voice-controlled system.

---

## Motivation

This project was built to explore voice-based interaction using Python. It shows how natural language commands can be used to control applications and perform automated tasks.

---

## Features

* Voice command recognition
* Text-to-speech responses
* Open websites using voice commands
* Google search using voice
* Tell the current system time
* Exit assistant using voice command

Example commands:

* "open youtube"
* "search python tutorials"
* "what time is it"
* "exit"

---

## Technologies Used

* Python
* SpeechRecognition
* pyttsx3
* PyAudio
* Webbrowser module

---

## Project Structure

ai-voice-assistant/

main.py
requirements.txt
README.md

modules/
speech_to_text.py
text_to_speech.py
command_handler.py

---

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/ai-voice-assistant.git

Navigate into the project folder:

cd ai-voice-assistant

Install required libraries:

pip install -r requirements.txt

---

## How It Works

1. The assistant listens to voice input using the microphone.
2. SpeechRecognition converts the voice into text.
3. The command handler processes the recognized command.
4. The assistant performs the action (open website, search, etc.).
5. pyttsx3 converts text responses into voice output.

---

## Future Improvements

* Add AI-based responses
* Support Telugu and English voice commands
* Add system control commands
* Integrate weather and news APIs
* Improve speech recognition accuracy

---

## Author

Chaitanya Choudary
B.Tech CSE (Artificial Intelligence & Machine Learning)
