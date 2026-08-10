from speech import speak
from listener import listen

speak("Hello, I am Jarvis. How can I help you? ")
while True:
    text = listen()
    print("You said : ", text)
    if text in ["exit", "quit", "goodbye"]:
        speak("Goodbye!")
        break
    if text:
        speak("I heard you say " + text)
