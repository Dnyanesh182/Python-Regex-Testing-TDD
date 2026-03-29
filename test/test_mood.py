# UC7 – Parameterized Testing (Multiple Inputs)

import pytest
from mood_analyser import analyse_mood


@pytest.mark.parametrize("msg, expected", [
    ("I am happy", "HAPPY"),
    ("Feeling very happy today", "HAPPY"),
    ("I am sad", "SAD"),
    ("Not feeling good", "SAD")
])
def test_analyse_mood_multiple(msg, expected):
    assert analyse_mood(msg) == expected