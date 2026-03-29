# UC8 – Refactor Code Using TDD Approach

import pytest
from mood_analyser import MoodAnalyser, MoodAnalyserException


def test_happy_message():
    analyser = MoodAnalyser("I am happy")
    assert analyser.analyse() == "HAPPY"


def test_sad_message():
    analyser = MoodAnalyser("I am sad")
    assert analyser.analyse() == "SAD"


def test_none_input():
    with pytest.raises(MoodAnalyserException):
        MoodAnalyser(None).analyse()


def test_empty_input():
    with pytest.raises(MoodAnalyserException):
        MoodAnalyser("").analyse()