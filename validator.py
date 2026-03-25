import re
import warnings
from custom_warn import *

def check_password(password : str) -> None:
    check_length_password(password)
    check_numeric_password(password)

def check_length_password(password : str) -> None:
    if len(password) < 8:
        warnings.warn(f"Password must be at least 8 characters", PasswordWarning)

def check_numeric_password(password : str) -> None:
    try:
        int(password)
        warnings.warn(f"The password should not consist only of numbers", PasswordWarning)
    except ValueError:
        pass

def check_email(email : str) -> None:
    check_type_email(email)

def check_type_email(email : str) -> None:
    try:
        if not "@" in email:
            warnings.warn(f"Email address must start with a @", EmailWarning)
        if not "." in email:
            warnings.warn(f"Email address must contain a .", EmailWarning)
        email = email.strip()
        email = re.split(r"@.", email)
        if len(email) != 3:
            warnings.warn(f"Not valid email", EmailWarning)
    except Exception as e:
        print("Error in check_type_email: ", e)