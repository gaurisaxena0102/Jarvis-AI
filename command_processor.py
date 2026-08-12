from speech import speak
import subprocess
from datetime import datetime


def process_command(command):

    command = command.lower().strip()
    if "exit" in command or "quit" in command:
        speak("Goodbye")
        return False

    if "open chrome" in command:
        subprocess.Popen(["start", "chrome"], shell=True)

    elif "open notepad" in command:
        subprocess.Popen(["notepad.exe"])

    elif "open calculator" in command:
        subprocess.Popen(["calc.exe"])
    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
    elif "date" in command:
        current_date = datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {current_date}")
    else:
        print("command not recognized")
    return True
