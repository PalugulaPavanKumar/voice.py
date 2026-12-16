print("Welcome to Voice Activated Personal Assistant!")
print("Project started successfully.")

from speech import speak, listen

speak("Hello I am Broccoli.")

command = listen()

print("Recognized command:", command)

import webbrowser
def open_website(command):

    if "youtube" in command:
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        webbrowser.open("https://www.google.com")

    elif "youtube" in command or "google" in command:
       open_website(command)
       speak("Opening website.")

from speech import speak, listen
from weather import get_weather
from news import get_news
from reminder import set_reminder
import datetime
import webbrowser


def assistant():

    speak("Hello! I am Broccoli.")
    speak("How can I help you?")

    while True:

        command = listen()

        if not command:
            continue

        # Greeting
        if "hello" in command:
            speak("Hello! Nice to meet you.")

        # Weather
        elif "weather" in command:
            speak("Tell me your city.")
            city = listen()

            if city:
                result = get_weather(city)
                speak(result)

        # News
        elif "news" in command:
            speak("Here are the latest headlines.")

            headlines = get_news()

            for headline in headlines:
                speak(headline)

        # Time
        elif "time" in command:
            current_time = datetime.datetime.now().strftime(
                "%I:%M %p"
            )
            speak("The current time is " + current_time)

        # Date
        elif "date" in command:
            today = datetime.datetime.now().strftime(
                "%d %B %Y"
            )
            speak("Today's date is " + today)

        # Reminder
        elif "reminder" in command:
            speak("Tell me the number of minutes.")

            minutes_text = listen()

            try:
                minutes = int(minutes_text)

                speak("What should I remind you about?")
                message = listen()

                if message:
                    result = set_reminder(minutes, message)
                    speak(result)

            except ValueError:
                speak("Please say the number in digits.")

        # Website
        elif "youtube" in command or "google" in command:
            if "youtube" in command:
                webbrowser.open("https://www.youtube.com")
                speak("Opening YouTube.")

            else:
                webbrowser.open("https://www.google.com")
                speak("Opening Google.")

        # Exit
        elif "stop" in command or "exit" in command:
            speak("Thank you for using me. Goodbye!")
            break

        else:
            speak("Sorry, I don't know that command.")


if __name__ == "__main__":
    assistant()

import webbrowser

from speech import speak, listen
import webbrowser

def open_website(command):

    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "instagram": "https://www.instagram.com",
        "facebook": "https://www.facebook.com",
        "whatsapp": "https://web.whatsapp.com",
        "github": "https://github.com",
        "chatgpt": "https://chatgpt.com",
        "amazon": "https://www.amazon.in",
        "flipkart": "https://www.flipkart.com",
        "linkedin": "https://www.linkedin.com"
    }

    for name, url in websites.items():
        if name in command:
            speak(f"Opening {name}")
            webbrowser.open(url)
            return True

    return False

command = listen()

print("You said:", command)

if command and "open" in command.lower():
    print("Opening website...")
    open_website(command.lower())