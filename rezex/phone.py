import re

def is_valid_bd_number(number: str) -> bool:
    """
    Validate a Bangladeshi mobile phone number.

    Rules:
    - Must be a string of digits, optionally starting with '+88' or '88'.
    - Local mobile numbers start with '01' followed by an operator code (3-9).
    - After the operator code, exactly 8 digits are required.
    - Entire string must match the pattern (no extra characters, spaces, or dashes).
    """
    if not isinstance(number, str):
        raise TypeError("Number must be str object!")
    
    number = number.strip()
    
    if not number:
        raise ValueError("Number can not be empty!")
    
    pattern = r"^(?:\+?88)?01[3-9]\d{8}$"

    if not re.match(pattern, number):
        return False

    return True
