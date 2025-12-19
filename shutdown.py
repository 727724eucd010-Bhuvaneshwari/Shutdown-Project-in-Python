import os
import pyttsx3
import time

engine = pyttsx3.init()

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  
engine.setProperty('rate', 175)
engine.setProperty('volume', 1.0)


engine.say("Hii  Boss ! Welcome back.")
engine.say("I am your assistant.")
engine.say("Would you like to shut down your laptop?  Power off Boss!!!")
engine.runAndWait()


response = input("Do you want to shut down? Type 'yes' or 'no': ").lower()

if response == "yes":
    engine.say("Alright. Initiating shutdown sequence.")
    engine.runAndWait()

    for i in range(5, 0, -1):
        print(f"Shutting down in {i}...")
        engine.say(str(i))
        engine.runAndWait()
        time.sleep(1)

    engine.say("Goodbye. Powering off now.")
    engine.runAndWait()

    os.system("shutdown /s /t 1")

elif response == "no":
    engine.say("Shutdown cancelled. Glad to keep you running")
    engine.runAndWait()
    print("Shutdown cancelled ✅")

else:
    engine.say("Invalid input. Shutdown cancelled.")
    engine.runAndWait()
    print("Invalid input ❌")
