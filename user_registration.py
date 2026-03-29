# UC9 – User Registration Validation System

import re

def validate_name(name):
    pattern = r'^[A-Z][a-z]{2,}$'
    return bool(re.match(pattern, name))


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    pattern = r'^\d{2} \d{10}$'
    return bool(re.match(pattern, phone))


def validate_password(password):
    pattern = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=]).{8,}$'
    return bool(re.match(pattern, password))


# Test cases
if __name__ == "__main__":
    user = {
        "first_name": "Dnyaneshwar",
        "last_name": "Potdar",
        "email": "test@gmail.com",
        "phone": "91 9876543210",
        "password": "Password@123"
    }

    print("First Name:", validate_name(user["first_name"]))
    print("Last Name:", validate_name(user["last_name"]))
    print("Email:", validate_email(user["email"]))
    print("Phone:", validate_phone(user["phone"]))
    print("Password:", validate_password(user["password"]))