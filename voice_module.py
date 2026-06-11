import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print("🤖:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("🧑:", text)
        return text.lower()
    except:
        return ""