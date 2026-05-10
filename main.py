from voice.listen import listen
from voice.speak import speak
from voice.wakeword import detect_wake_word


from assistant.brain import ask_ai
from assistant.router import detect_intent

from automation.system import *

print("Nova Assistant Started")

speak("Nova Assistant Activated")

while True:

    # Wait for wake word
    if not detect_wake_word():
        continue

    speak("Yes")

    command = listen()

    print("You said:", command)

    if command == "":
        continue

    intent = detect_intent(command)

    print("Intent:", intent)

    # OPEN CHROME

    if intent == "open_chrome":

        speak("Opening Chrome")

        open_chrome()

    # OPEN NOTEPAD

    elif intent == "open_notepad":

        speak("Opening Notepad")

        open_notepad()

    # OPEN CALCULATOR

    elif intent == "open_calculator":

        speak("Opening Calculator")

        open_calculator()

    # EXIT

    elif "exit" in command:

        speak("Goodbye")

        break

    # AI CHAT

    else:

        response = ask_ai(command)

        print("AI:", response)

        speak(response)
