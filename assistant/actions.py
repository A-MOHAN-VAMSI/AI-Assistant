def decide_action(command):

    command = command.lower()

    if "youtube" in command:
        return "youtube"

    elif "google" in command:
        return "google"

    elif "notepad" in command:
        return "notepad"

    return "chat"