# rezex

### A small Python package for validating

- Email addresses
- Bangladeshi mobile phone numbers


# Installation

```bash
pip install rezex
```


## Usage

```python
from rezex import (
    is_valid_email, 
    is_valid_bd_number,
    is_valid_url
)

print(is_valid_email("user@example.com"))         # True
print(is_valid_email("user@example"))             # False

print(is_valid_bd_number("+8801712345678"))       # True
print(is_valid_bd_number("+88017123456"))         # False

print(is_valid_url("https://google.com/"))       # True
print(is_valid_url("https://google..com/"))      # False
```
