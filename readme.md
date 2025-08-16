# rezex validator

A small Python package for validating:

- Email addresses
- Bangladeshi mobile phone numbers

## Usage

```python
from rezex import is_valid_email, is_valid_bd_number

print(is_valid_email("user@example.com"))          # True
print(is_valid_bd_number("+8801712345678"))       # True
