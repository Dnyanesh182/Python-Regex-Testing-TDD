# UC10 – Full System with Testing & Clean Code

import pytest
from service import register_user
from exceptions import ValidationException


def test_valid_user():
    user = {
        "first_name": "Dnyaneshwar",
        "last_name": "Potdar",
        "email": "test@gmail.com",
        "phone": "91 9876543210",
        "password": "Password@123"
    }
    assert register_user(user) == "User Registered Successfully"


def test_invalid_email():
    user = {
        "first_name": "Dnyaneshwar",
        "last_name": "Potdar",
        "email": "invalid-email",
        "phone": "91 9876543210",
        "password": "Password@123"
    }
    with pytest.raises(ValidationException):
        register_user(user)