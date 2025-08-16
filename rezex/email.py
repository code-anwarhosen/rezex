import re

def is_valid_email(email: str) -> bool:
    """
    Validate email format with practical rules:
    
    - Local part must start and end with alphanumeric
    - Allows . _ % + - in between
    - Domain must start and end with alphanumeric
    - Allows . and - in between
    - TLD must be at least 2 letters
    - No consecutive special characters like .. or --
    """
    
    if not isinstance(email, str):
        raise TypeError("Email must be str object!")
    
    email = email.strip()
    if not email:
        raise ValueError("Email can not be empty!")
    
    pattern = (
        r"^[a-zA-Z0-9]"                   # start with alphanumeric
        r"[a-zA-Z0-9._%+-]{0,50}"         # middle part
        r"[a-zA-Z0-9]"                    # end with alphanumeric
        r"@"                              # literal @
        r"[a-zA-Z0-9]"                    # domain starts with alphanumeric
        r"[a-zA-Z0-9.-]{0,50}[a-zA-Z0-9]" # domain middle + end
        r"\.[A-Za-z]{2,12}$"              # TLD
    )

    if not re.match(pattern, email):
        return False

    # extra: forbid consecutive dots or dashes
    if re.search(r"[._%+\-]{2,}", email):
        return False

    return True
