import random
import pyttsx3
import speech_recognition as sr


recognizer = sr.Recognizer()

with sr.Microphone() as source:
            print("Calibrating for ambient noise, please wait...")
            recognizer.adjust_for_ambient_noise(source, duration=1.5)
            print("Energy threshold:", recognizer.energy_threshold)


def speak(text):
    try:
        
            print(f"[speak] Trying to say: {text}")
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
            engine.stop()
            del engine
            print("[speak] Done speaking")
    except Exception as e:
        print("[speak] FAILED:", e)


n = random.randint(1, 100)

guesses = 0

while True:
    try:
        speak("Guess the number:")
        a = int(input("Guess the number: "))
        guesses += 1

        if a > n:
            print("Lower number please")
            speak("Think about lower number")

        elif a < n:
            print("Higher number please")
            speak("Think about higher number")

        else:
            print(f"You have guessed the number {n} correctly in {guesses} attempts")
            speak(f"Congratulations! You guessed the number in {guesses} attempts.")
            break

    except ValueError:
        print("Please enter a valid number.")
        speak("Please enter a valid number.")