import speech_recognition as sr

def detect_wake_word():

    recognizer = sr.Recognizer()

    mic = sr.Microphone()

    with mic as source:

        recognizer.adjust_for_ambient_noise(
            source
        )

        print("Waiting for wake word: 'Hey NOVA'...")

        while True:

            try:

                audio = recognizer.listen(
                    source,
                    phrase_time_limit=2
                )

                text = recognizer.recognize_google(
                    audio
                ).lower()

                print("Heard:", text)

                if "hey nova" in text:

                    print("Wake word detected!")

                    return True

            except:
                pass