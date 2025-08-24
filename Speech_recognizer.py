import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser

# Initialize recognizer & TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Speak text aloud."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Capture voice input and return recognized text."""
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio) 
            print(f"🗣 You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Speech service unavailable.")
            return ""

def process_command(command):
    """Map recognized command to actions."""
    if "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")

    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            speak(f"Searching Google for {query}")
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
        else:
            speak("What do you want me to search for?")

    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("Sorry, I don't know that command yet.")

def main():
    speak("Hello! I am your voice assistant. How can I help?")
    while True:
        command = listen()
        if command:
            process_command(command)

if __name__ == "__main__":
    main()
