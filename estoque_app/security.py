# security.py
import os, hashlib, hmac

ITERATIONS = 120_000
KEYLEN = 32
ALGO = 'sha256'

def hash_password(plain: str) -> tuple[bytes, bytes]:
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac(ALGO, plain.encode(), salt, ITERATIONS, dklen=KEYLEN)
    return dk, salt

def verify_password(plain: str, stored_hash: bytes, salt: bytes) -> bool:
    test = hashlib.pbkdf2_hmac(ALGO, plain.encode(), salt, ITERATIONS, dklen=KEYLEN)
    return hmac.compare_digest(test, stored_hash)
