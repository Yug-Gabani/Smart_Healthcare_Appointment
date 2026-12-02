import hashlib
import hmac
import os
from datetime import datetime, timedelta, timezone
from typing import Optional, Union, Any
import jwt
from backend.app.core.config import settings
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_hash_password__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_hash_password__mutmut)
def hash_password(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_orig(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_1(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = None
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_2(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(None).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_3(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(17).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_4(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = None
    return f"{salt}${key}"


def x_hash_password__mutmut_5(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        None,
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_6(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        None,
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_7(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        None,
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_8(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        None,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_9(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_10(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_11(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_12(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_13(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "XXsha256XX",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_14(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "SHA256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_15(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(None),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_16(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("XXutf-8XX"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_17(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("UTF-8"),
        salt.encode("utf-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_18(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode(None),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_19(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("XXutf-8XX"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_20(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("UTF-8"),
        100000,
    ).hex()
    return f"{salt}${key}"


def x_hash_password__mutmut_21(password: str) -> str:
    """Hash a password using PBKDF2 HMAC-SHA256 with a secure random salt."""
    salt = os.urandom(16).hex()
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100001,
    ).hex()
    return f"{salt}${key}"

mutants_x_hash_password__mutmut['_mutmut_orig'] = x_hash_password__mutmut_orig # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_1'] = x_hash_password__mutmut_1 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_2'] = x_hash_password__mutmut_2 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_3'] = x_hash_password__mutmut_3 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_4'] = x_hash_password__mutmut_4 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_5'] = x_hash_password__mutmut_5 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_6'] = x_hash_password__mutmut_6 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_7'] = x_hash_password__mutmut_7 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_8'] = x_hash_password__mutmut_8 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_9'] = x_hash_password__mutmut_9 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_10'] = x_hash_password__mutmut_10 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_11'] = x_hash_password__mutmut_11 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_12'] = x_hash_password__mutmut_12 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_13'] = x_hash_password__mutmut_13 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_14'] = x_hash_password__mutmut_14 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_15'] = x_hash_password__mutmut_15 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_16'] = x_hash_password__mutmut_16 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_17'] = x_hash_password__mutmut_17 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_18'] = x_hash_password__mutmut_18 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_19'] = x_hash_password__mutmut_19 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_20'] = x_hash_password__mutmut_20 # type: ignore # mutmut generated
mutants_x_hash_password__mutmut['x_hash_password__mutmut_21'] = x_hash_password__mutmut_21 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_verify_password__mutmut)
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_orig(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_1(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = None
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_2(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split(None)
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_3(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("XX$XX")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_4(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = None
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_5(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            None,
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_6(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            None,
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_7(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            None,
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_8(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            None,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_9(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_10(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_11(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_12(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_13(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "XXsha256XX",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_14(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "SHA256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_15(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode(None),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_16(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("XXutf-8XX"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_17(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("UTF-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_18(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode(None),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_19(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("XXutf-8XX"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_20(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("UTF-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_21(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100001,
        ).hex()
        return hmac.compare_digest(key, computed)
    except Exception:
        return False


def x_verify_password__mutmut_22(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(None, computed)
    except Exception:
        return False


def x_verify_password__mutmut_23(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, None)
    except Exception:
        return False


def x_verify_password__mutmut_24(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(computed)
    except Exception:
        return False


def x_verify_password__mutmut_25(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored salt$hash string."""
    try:
        salt, key = hashed_password.split("$")
        computed = hashlib.pbkdf2_hmac(
            "sha256",
            plain_password.encode("utf-8"),
            salt.encode("utf-8"),
            100000,
        ).hex()
        return hmac.compare_digest(key, )
    except Exception:
        return False

mutants_x_verify_password__mutmut['_mutmut_orig'] = x_verify_password__mutmut_orig # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_1'] = x_verify_password__mutmut_1 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_2'] = x_verify_password__mutmut_2 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_3'] = x_verify_password__mutmut_3 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_4'] = x_verify_password__mutmut_4 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_5'] = x_verify_password__mutmut_5 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_6'] = x_verify_password__mutmut_6 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_7'] = x_verify_password__mutmut_7 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_8'] = x_verify_password__mutmut_8 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_9'] = x_verify_password__mutmut_9 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_10'] = x_verify_password__mutmut_10 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_11'] = x_verify_password__mutmut_11 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_12'] = x_verify_password__mutmut_12 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_13'] = x_verify_password__mutmut_13 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_14'] = x_verify_password__mutmut_14 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_15'] = x_verify_password__mutmut_15 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_16'] = x_verify_password__mutmut_16 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_17'] = x_verify_password__mutmut_17 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_18'] = x_verify_password__mutmut_18 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_19'] = x_verify_password__mutmut_19 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_20'] = x_verify_password__mutmut_20 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_21'] = x_verify_password__mutmut_21 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_22'] = x_verify_password__mutmut_22 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_23'] = x_verify_password__mutmut_23 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_24'] = x_verify_password__mutmut_24 # type: ignore # mutmut generated
mutants_x_verify_password__mutmut['x_verify_password__mutmut_25'] = x_verify_password__mutmut_25 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_create_access_token__mutmut)
def create_access_token(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_orig(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_1(
    subject: Union[str, Any],
    role: str = "XXpatientXX",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_2(
    subject: Union[str, Any],
    role: str = "PATIENT",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_3(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = None
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_4(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) - timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_5(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(None) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_6(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=None)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_7(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = None
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_8(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "XXexpXX": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_9(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "EXP": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_10(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "XXsubXX": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_11(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "SUB": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_12(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(None),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_13(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "XXroleXX": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_14(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "ROLE": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_15(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "XXiatXX": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_16(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "IAT": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_17(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(None),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_18(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(None, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_19(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, None, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_20(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=None)


def x_create_access_token__mutmut_21(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_22(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, algorithm=settings.ALGORITHM)


def x_create_access_token__mutmut_23(
    subject: Union[str, Any],
    role: str = "patient",
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Generate a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "exp": expire,
        "sub": str(subject),
        "role": role,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, )

mutants_x_create_access_token__mutmut['_mutmut_orig'] = x_create_access_token__mutmut_orig # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_1'] = x_create_access_token__mutmut_1 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_2'] = x_create_access_token__mutmut_2 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_3'] = x_create_access_token__mutmut_3 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_4'] = x_create_access_token__mutmut_4 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_5'] = x_create_access_token__mutmut_5 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_6'] = x_create_access_token__mutmut_6 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_7'] = x_create_access_token__mutmut_7 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_8'] = x_create_access_token__mutmut_8 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_9'] = x_create_access_token__mutmut_9 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_10'] = x_create_access_token__mutmut_10 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_11'] = x_create_access_token__mutmut_11 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_12'] = x_create_access_token__mutmut_12 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_13'] = x_create_access_token__mutmut_13 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_14'] = x_create_access_token__mutmut_14 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_15'] = x_create_access_token__mutmut_15 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_16'] = x_create_access_token__mutmut_16 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_17'] = x_create_access_token__mutmut_17 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_18'] = x_create_access_token__mutmut_18 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_19'] = x_create_access_token__mutmut_19 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_20'] = x_create_access_token__mutmut_20 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_21'] = x_create_access_token__mutmut_21 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_22'] = x_create_access_token__mutmut_22 # type: ignore # mutmut generated
mutants_x_create_access_token__mutmut['x_create_access_token__mutmut_23'] = x_create_access_token__mutmut_23 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_decode_access_token__mutmut)
def decode_access_token(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_orig(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_1(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = None
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_2(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(None, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_3(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, None, algorithms=[settings.ALGORITHM])
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_4(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=None)
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_5(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_6(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, algorithms=[settings.ALGORITHM])
        return payload
    except Exception:
        return None


def x_decode_access_token__mutmut_7(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, )
        return payload
    except Exception:
        return None

mutants_x_decode_access_token__mutmut['_mutmut_orig'] = x_decode_access_token__mutmut_orig # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_1'] = x_decode_access_token__mutmut_1 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_2'] = x_decode_access_token__mutmut_2 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_3'] = x_decode_access_token__mutmut_3 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_4'] = x_decode_access_token__mutmut_4 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_5'] = x_decode_access_token__mutmut_5 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_6'] = x_decode_access_token__mutmut_6 # type: ignore # mutmut generated
mutants_x_decode_access_token__mutmut['x_decode_access_token__mutmut_7'] = x_decode_access_token__mutmut_7 # type: ignore # mutmut generated
