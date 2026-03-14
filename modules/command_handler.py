import os
import datetime
import webbrowser
from modules.text_to_speech import speak

# Websites
sites = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "chatgpt": "https://chat.openai.com"
}

# Local system apps
apps = {
    "calculator": "calc",
    "notepad": "notepad",
    "paint": "mspaint",
    "command prompt": "cmd",
    "file explorer": "explorer",
    "task manager": "taskmgr",
    "control panel": "control",
    "settings": "start ms-settings:"
}

def process_command(command):

    if command.startswith("open"):
        site = command.replace("open", "").strip()

        if site in sites:
            webbrowser.open(sites[site])
            speak(f"Opening {site}")

        elif site in apps:
            os.system(apps[site])
            speak(f"Opening {site}")

        else:
            speak("I cannot find that application or website")

    elif command.startswith("search"):
        query = command.replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak("Searching on Google")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")

    elif "exit" in command:
        speak("Goodbye")
        exit()

    else:
        speak("I cannot handle that command yet")