# RESPONSIBLE FOR MICROPHONE INPUT AND SPEECH RECOGNITION

import speech_recognition as sr

recognizer = sr.Recognizer()
recognizer.pause_threshold = 1


def listen():
    with sr.Microphone() as source:
        print("Listening....")
        audio = recognizer.listen(source)
    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""
