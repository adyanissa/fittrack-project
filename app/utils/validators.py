# app/utils/validators.py
"""
Regex validators for data validation
Required by project specifications
"""
import re
from typing import Optional, Tuple


class Validators:
    """Collection of regex-based validators"""

    # ============= Regex Patterns =============

    # Email validation (standard format)
    EMAIL_REGEX = re.compile(
        r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )

    # Israeli phone number (05X-XXXXXXX)
    PHONE_IL_REGEX = re.compile(
        r'^05[0-9]{8}$'
    )

    # International phone format
    PHONE_INTL_REGEX = re.compile(
        r'^\+?[0-9]{10,15}$'
    )

    # Israeli ID number (9 digits)
    ID_NUMBER_REGEX = re.compile(
        r'^[0-9]{9}$'
    )

    # Strong password (min 8 chars, upper, lower, digit, special)
    PASSWORD_REGEX = re.compile(
        r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
    )

    # ============= Validation Methods =============

    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        if not email:
            return False
        return bool(Validators.EMAIL_REGEX.match(email.strip().lower()))

    @staticmethod
    def validate_phone(phone: str, allow_international: bool = True) -> bool:
        """Validate phone number (Israeli or international)"""
        if not phone:
            return False

        # Clean phone number
        phone_clean = phone.strip().replace('-', '').replace(' ', '')

        # Try Israeli format
        if Validators.PHONE_IL_REGEX.match(phone_clean):
            return True

        # Try international format
        if allow_international and Validators.PHONE_INTL_REGEX.match(phone_clean):
            return True

        return False

    @staticmethod
    def validate_id_number(id_num: str) -> bool:
        """Validate Israeli ID number (9 digits with Luhn algorithm)"""
        if not id_num or not Validators.ID_NUMBER_REGEX.match(id_num):
            return False

        # Luhn algorithm validation
        total = 0
        for i, digit in enumerate(id_num):
            num = int(digit)
            # Multiply every second digit by 2
            if i % 2 == 1:
                num *= 2
            # If result is 2 digits, sum them
            if num > 9:
                num = num // 10 + num % 10
            total += num

        return total % 10 == 0

    @staticmethod
    def validate_password(password: str, min_length: int = 8) -> Tuple[bool, Optional[str]]:
        """
        Validate password strength
        Returns: (is_valid, error_message)
        """
        if not password:
            return False, "Password cannot be empty"

        if len(password) < min_length:
            return False, f"Password must be at least {min_length} characters"

        if not re.search(r'[a-z]', password):
            return False, "Password must contain at least one lowercase letter"

        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter"

        if not re.search(r'\d', password):
            return False, "Password must contain at least one digit"

        if not re.search(r'[@$!%*?&]', password):
            return False, "Password must contain at least one special character (@$!%*?&)"

        return True, None

    @staticmethod
    def sanitize_string(value: str) -> str:
        """Remove extra whitespace and normalize string"""
        if not value:
            return ""
        return " ".join(value.strip().split())


# ============= Helper Functions for Pydantic =============

def validate_email_field(value: str) -> str:
    """Pydantic validator for email field"""
    if not Validators.validate_email(value):
        raise ValueError('Invalid email format')
    return value.strip().lower()


def validate_phone_field(value: str) -> str:
    """Pydantic validator for phone field"""
    if not Validators.validate_phone(value):
        raise ValueError('Invalid phone number format')
    return value.strip()


def validate_id_number_field(value: str) -> str:
    """Pydantic validator for ID number field"""
    if not Validators.validate_id_number(value):
        raise ValueError('Invalid ID number')
    return value.strip()


def validate_password_field(value: str) -> str:
    """Pydantic validator for password field"""
    is_valid, error_msg = Validators.validate_password(value)
    if not is_valid:
        raise ValueError(error_msg)
    return value