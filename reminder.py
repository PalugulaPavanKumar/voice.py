import threading
from speech import speak

def set_reminder(minutes, message):

    def reminder_task():
        threading.Event().wait(minutes * 60)
        speak("Reminder: " + message)

    thread = threading.Thread(
        target=reminder_task,
        daemon=True
    )

    thread.start()

    return f"Reminder set for {minutes} minutes."