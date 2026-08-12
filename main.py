from speech import speak
from listener import listen
from command_processor import process_command

speak("Hello, I am Jarvis. How can I help you? ")
while True:
    text = listen()
    print("You said : ", text)

    if not process_command(text):
        break
