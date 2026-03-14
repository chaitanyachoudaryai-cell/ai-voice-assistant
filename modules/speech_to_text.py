import speech_recognition as sr
from modules.text_to_speech import speak

def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")
        
        speak("I'm listening")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        command = recognizer.recognize_google(audio)
        print("You said:", command)

        return command.lower()

    except sr.UnknownValueError:

        speak("I didn't understand")
        return ""

    except sr.RequestError:

        speak("Speech service error")
        return ""