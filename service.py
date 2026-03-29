# UC10 – Full System with Testing & Clean Code

from validator import validate_name, validate_email, validate_phone, validate_password
from exceptions import ValidationException

def register_user(user):
    if not validate_name(user["first_name"]):
        raise ValidationException("Invalid First Name")
    
    if not validate_name(user["last_name"]):
        raise ValidationException("Invalid Last Name")
    
    if not validate_email(user["email"]):
        raise ValidationException("Invalid Email")
    
    if not validate_phone(user["phone"]):
        raise ValidationException("Invalid Phone Number")
    
    if not validate_password(user["password"]):
        raise ValidationException("Invalid Password")
    
    return "User Registered Successfully"