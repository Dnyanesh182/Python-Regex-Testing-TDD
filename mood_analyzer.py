# UC6 – Write Unit Tests for Mood Analyser (Pytest)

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