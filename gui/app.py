import threading
import customtkinter as ctk
from voice.wakeword import detect_wake_word
from voice.listen import listen
from voice.speak import speak

from assistant.brain import ask_ai
from assistant.router import detect_intent

from automation.system import *

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.geometry("700x500")

app.title("Nova AI Assistant")

# TITLE

title = ctk.CTkLabel(
    app,
    text="Nova AI Assistant",
    font=("Arial", 28)
)

title.pack(pady=20)

# CHAT BOX

chatbox = ctk.CTkTextbox(
    app,
    width=600,
    height=300,
    font=("Arial", 16)
)

chatbox.pack(pady=20)

# STATUS LABEL

status = ctk.CTkLabel(
    app,
    text="Ready",
    font=("Arial", 18)
)

status.pack(pady=10)

# MAIN FUNCTION

def process_command():

    status.configure(text="Listening...")

    app.update()

    command = listen()

    if command == "":
        status.configure(text="Didn't hear anything")
        return

    chatbox.insert("end", f"\nYou: {command}\n")

    intent = detect_intent(command)

    # OPEN CHROME

    if intent == "open_chrome":

        response = "Opening Chrome"

        open_chrome()

    # OPEN NOTEPAD

    elif intent == "open_notepad":

        response = "Opening Notepad"

        open_notepad()

    # OPEN CALCULATOR

    elif intent == "open_calculator":

        response = "Opening Calculator"

        open_calculator()

    # EXIT

    elif "exit" in command:

        response = "Goodbye"

        speak(response)

        app.destroy()

        return

    # AI CHAT

    else:

        response = ask_ai(command)

    chatbox.insert("end", f"Nova: {response}\n")

    speak(response)

    status.configure(text="Ready")

def wake_word_loop():

    while True:

        detected = detect_wake_word()

        if detected:

            process_command()
# MIC BUTTON

mic_button = ctk.CTkButton(
    app,
    text="🎤 Speak",
    font=("Arial", 20),
    width=200,
    height=60,
    command=lambda: threading.Thread(
    target=process_command
).start()
)

mic_button.pack(pady=20)

threading.Thread(
    target=wake_word_loop,
    daemon=True
).start()

app.mainloop()