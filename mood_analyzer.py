# UC8 – Refactor Code Using TDD Approach

class MoodAnalyserException(Exception):
    pass


class MoodAnalyser:
    def __init__(self, message):
        self.message = message

    def analyse(self):
        if self.message is None:
            raise MoodAnalyserException("Input cannot be None")
        
        if self.message.strip() == "":
            raise MoodAnalyserException("Input cannot be empty")
        
        if "happy" in self.message.lower():
            return "HAPPY"
        return "SAD"