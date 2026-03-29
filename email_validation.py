import re

def extract_email_parts(email):
    pattern = r'^([\w\.-]+)@([\w\.-]+)\.\w+$'
    
    match = re.match(pattern, email)
    
    if match:
        username, domain = match.groups()
        return username, domain.split('.')[0]
    else:
        return "Invalid Email", "Invalid Email"


# Test cases
if __name__ == "__main__":
    emails = [
        "test@gmail.com",
        "user.name@yahoo.com",
        "abc123@company.co.in",
        "invalid-email@.com"
    ]

    for email in emails:
        username, domain = extract_email_parts(email)
        print(f"{email} -> Username: {username}, Domain: {domain}")