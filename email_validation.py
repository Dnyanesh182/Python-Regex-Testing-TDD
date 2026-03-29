import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9]+[._+-]?[a-zA-Z0-9]+@[a-zA-Z0-9-]+(\.[a-zA-Z]{2,})+$'
    
    if re.match(pattern, email):
        return "Valid Email"
    else:
        return "Invalid Email"


# Test cases
if __name__ == "__main__":
    emails = [
        "abc.xyz@gmail.co.in",     # valid (subdomain)
        "abc+test@gmail.com",     # valid (special char)
        "user_name@yahoo.com",    # valid
        "user..name@gmail.com",   # invalid
        "user@.com",              # invalid
        "user@domain"             # invalid
    ]

    for email in emails:
        print(f"{email} -> {validate_email(email)}")