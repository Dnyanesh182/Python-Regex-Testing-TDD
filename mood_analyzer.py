class MoodAnalyserException(Exception):
    pass


def analyse_mood(message):
    if message is None:
        raise MoodAnalyserException("Input cannot be None")
    
    if message.strip() == "":
        raise MoodAnalyserException("Input cannot be empty")
    
    if "happy" in message.lower():
        return "HAPPY"
    else:
        return "SAD"


# Test cases
if __name__ == "__main__":
    messages = [
        "I am happy",
        "",
        None,
        "I am sad"
    ]

    for msg in messages:
        try:
            print(f"Message: {msg} -> Mood: {analyse_mood(msg)}")
        except MoodAnalyserException as e:
            print(f"Message: {msg} -> Error: {e}")