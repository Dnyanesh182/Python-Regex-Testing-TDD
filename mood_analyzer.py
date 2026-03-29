def analyse_mood(message):
    if "happy" in message.lower():
        return "HAPPY"
    else:
        return "SAD"


# Test cases
if __name__ == "__main__":
    messages = [
        "I am very happy today",
        "This is a sad day",
        "Feeling happy and excited",
        "Not feeling good"
    ]

    for msg in messages:
        print(f"Message: '{msg}' -> Mood: {analyse_mood(msg)}")