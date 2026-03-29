# UC10 – Full System with Testing & Clean Code

import re

def validate_name(name):
    return bool(re.match(r'^[A-Z][a-z]{2,}$', name))

def validate_email(email):
    return bool(re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email))

def validate_phone(phone):
    return bool(re.match(r'^\d{2} \d{10}$', phone))

def validate_password(password):
    return bool(re.match(r'^(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=]).{8,}$', password))