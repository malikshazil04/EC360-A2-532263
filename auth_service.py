import hashlib
import secrets


def hash_password(password):
    salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        100000
    )
    return salt + ":" + hashed.hex()


def verify_password(password, stored_hash):
    salt, expected_hash = stored_hash.split(":")
    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        100000
    )
    return hashed.hex() == expected_hash


def register_user(email, password):
    return {
        "email": email,
        "password_hash": hash_password(password)
    }