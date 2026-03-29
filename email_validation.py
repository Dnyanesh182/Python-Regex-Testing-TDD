import re

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    
    if re.match(pattern, email):
        return "Valid Email"
    else:
        return "Invalid Email"


# Test cases
if __name__ == "__main__":
    emails = [
        "test@gmail.com",
        "user.name@yahoo.com",
        "user123@domain.co.in",
        "invalid-email@.com",
        "abc@domain"
    ]

    for email in emails:
        print(f"{email} -> {validate_email(email)}")