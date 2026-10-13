import hashlib
import random


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def make_reset_token():
    return str(random.randint(100000, 999999))


def check_password(stored_hash, password):
    return hash_password(password) == stored_hash