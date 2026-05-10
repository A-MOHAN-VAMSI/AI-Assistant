def detect_intent(command):

    command = command.lower()

    if (
        "open chrome" in command
        or "launch browser" in command
        or "open internet" in command
    ):
        return "open_chrome"

    elif "open notepad" in command:
        return "open_notepad"

    elif "open calculator" in command:
        return "open_calculator"
    elif "what time is it" in command or "current time" in command:
        return "current_time"
    elif "what's the weather" in command or "weather forecast" in command:
        return "weather"
    elif "play music" in command or "start music" in command:
        return "play_music"
    elif "stop music" in command or "pause music" in command:
        return "stop_music"
    elif "tell me a joke" in command or "make me laugh" in command:
        return "joke"
    elif "what's the news" in command or "latest news" in command:
        return "news"
    
    return "chat"
