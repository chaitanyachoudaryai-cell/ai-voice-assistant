import time

from modules.speech_to_text import listen
from modules.command_handler import process_command
from modules.text_to_speech import speak


def main():

    speak("Assistant started")

    while True:
        command = listen()

        if command:
            process_command(command)

        

if __name__ == "__main__":
    main()