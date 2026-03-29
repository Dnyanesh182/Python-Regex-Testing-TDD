# UC6 – Write Unit Tests for Mood Analyser (Pytest)

import pytest
from mood_analyser import analyse_mood, MoodAnalyserException


def test_happy_message():
    assert analyse_mood("I am happy") == "HAPPY"


def test_sad_message():
    assert analyse_mood("I am sad") == "SAD"


def test_none_input():
    with pytest.raises(MoodAnalyserException):
        analyse_mood(None)


def test_empty_input():
    with pytest.raises(MoodAnalyserException):
        analyse_mood("")