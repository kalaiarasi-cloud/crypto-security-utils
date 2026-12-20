"""Secure password hashing with bcrypt (automatic salt + work factor)."""
import bcrypt

WORK_FACTOR = 12  # higher = slower = harder to brute force


def hash_password(password: str) -> bytes:
    salt = bcrypt.gensalt(rounds=WORK_FACTOR)  # random salt per password
    return bcrypt.hashpw(password.encode("utf-8"), salt)


def verify_password(password: str, hashed: bytes) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed)


if __name__ == "__main__":
    pwd = "MyStrongPassword@123"
    hashed = hash_password(pwd)
    print("Hash:", hashed.decode())
    print("Correct password:", verify_password(pwd, hashed))
    print("Wrong password:", verify_password("wrong-pass", hashed))
