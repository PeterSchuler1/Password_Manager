import hashlib
import secrets
import string
from typing import Dict

LETTER_POOL = string.ascii_letters
DIGIT_POOL = string.digits
PEPPER_SYMBOL_POOL = "!@#$%^&*()"
SALT_SYMBOL_POOL = string.punctuation

PASSWORD_SYMBOL_MAP = {
    "!": "111",
    "@": "222",
    "#": "333",
    "$": "444",
    "%": "555",
    "^": "666",
    "&": "777",
    "*": "888",
    "(": "999",
    ")": "000",
}


def generate_pepper() -> str:
    """Three characters: random number, random letter, random symbol."""
    return (
        secrets.choice(DIGIT_POOL)
        + secrets.choice(LETTER_POOL)
        + secrets.choice(PEPPER_SYMBOL_POOL)
    )



def generate_salt(length: int = 20) -> str:
    """Twenty random characters: numbers, letters, or symbols."""
    pool = LETTER_POOL + DIGIT_POOL + SALT_SYMBOL_POOL
    return "".join(secrets.choice(pool) for _ in range(length))



def encode_text(value: str) -> str:
    """
    Converts text into digits so the toy formula can run.

    Rules used:
    - letters -> alphabet position (a=1, ..., z=26)
    - digits -> kept as-is
    - supported symbols in PASSWORD_SYMBOL_MAP -> mapped values
    - any other symbol -> 123123
    """
    encoded_parts = []

    for ch in value:
        if ch.isalpha():
            encoded_parts.append(str(ord(ch.lower()) - 96))
        elif ch.isdigit():
            encoded_parts.append(ch)
        elif ch in PASSWORD_SYMBOL_MAP:
            encoded_parts.append(PASSWORD_SYMBOL_MAP[ch])
        else:
            encoded_parts.append("123123")

    return "".join(encoded_parts)



def demo_formula(numeric_x: int) -> str:
    """
    Demonstration-only transform inspired by the supplied expression.

    Because the original expression is ambiguous and would produce numbers far too
    large for normal storage, this function compresses the value with SHA-256
    after applying a deterministic arithmetic transform.
    """
    part_one = pow(9, max(numeric_x - 3, 0), 2**256 - 189)
    part_two = (13 * 24 * numeric_x)
    part_three = pow(12, numeric_x + 5, 2**256 - 189)
    combined = (part_one + part_two + part_three) % (2**256 - 189)
    return hashlib.sha256(str(combined).encode("utf-8")).hexdigest()



def demo_hash_password(password: str) -> Dict[str, str]:
    """
    Returns the values you would store for this classroom/demo example.

    IMPORTANT:
    - This is NOT suitable for real password storage.
    - For real systems use Argon2id, scrypt, or bcrypt through a vetted library.
    """
    pepper = generate_pepper()
    salt = generate_salt(20)

    encoded_password = encode_text(password)
    encoded_pepper = encode_text(pepper)
    encoded_salt = encode_text(salt)

    x = encoded_password + encoded_pepper + encoded_salt
    hash_value = demo_formula(int(x))

    return {
        "salt": salt,
        "pepper": pepper,
        "hash": hash_value,
    }



def verify_demo_password(password: str, salt: str, pepper: str, stored_hash: str) -> bool:
    encoded_password = encode_text(password)
    encoded_pepper = encode_text(pepper)
    encoded_salt = encode_text(salt)
    x = encoded_password + encoded_pepper + encoded_salt
    candidate_hash = demo_formula(int(x))
    return secrets.compare_digest(candidate_hash, stored_hash)


# Example Flask usage:
#
# from flask import Flask, request
# from demo_hash_example import demo_hash_password
#
# app = Flask(__name__)
#
# @app.post('/register')
# def register():
#     password = request.form['password']
#     result = demo_hash_password(password)
#     # Save result['hash'], result['salt'], and result['pepper'] to your database
#     return {'status': 'ok'}
