from config import (MIN_PASSWORD_LENGTH,PASSWORD_SYMBOLS,
    MAX_PASSWORD_LENGTH,BCRYPT_ROUNDS)

import string
import bcrypt

def verify_password( password: str,stored_pass:bytes) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), stored_pass)

    except ValueError:  # [إصلاح] خطأ bcrypt وليس sqlite3
        return False

    except Exception:
        return False

    
def validate_password(password: str):
    if len(password) < MIN_PASSWORD_LENGTH or len(password) > MAX_PASSWORD_LENGTH:
      raise ValueError(f"Password must be between {MIN_PASSWORD_LENGTH} and {MAX_PASSWORD_LENGTH} characters long.")

    if not password.isascii():
        raise ValueError("Use English characters only.")

    rules = {
        "Uppercase" : string.ascii_uppercase,
        "Lowercase" : string.ascii_lowercase,
        "Numbers" : string.digits,
        "Sympols" : PASSWORD_SYMBOLS
    }

    for name , chars in rules.items():
        if not any(c in chars for c in password):
            raise ValueError(f"Password must contain at least one {name}.")


def hash_password(password: str) -> bytes:
    validate_password(password)
   
    salt = bcrypt.gensalt(rounds=BCRYPT_ROUNDS)
    
    return bcrypt.hashpw(password.encode("utf-8"), salt)

