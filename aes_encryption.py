"""AES-256-GCM authenticated encryption with random IV (nonce)."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def generate_key() -> bytes:
    return AESGCM.generate_key(bit_length=256)


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b"") -> bytes:
    iv = os.urandom(12)  # fresh random IV every time
    ciphertext = AESGCM(key).encrypt(iv, plaintext, aad)
    return iv + ciphertext  # store IV with ciphertext


def decrypt(key: bytes, data: bytes, aad: bytes = b"") -> bytes:
    iv, ciphertext = data[:12], data[12:]
    return AESGCM(key).decrypt(iv, ciphertext, aad)


if __name__ == "__main__":
    key = generate_key()
    message = b"Secret message for RabTech Task 05"
    encrypted = encrypt(key, message)
    decrypted = decrypt(key, encrypted)
    print("Encrypted (hex):", encrypted.hex())
    print("Decrypted:", decrypted.decode())
    assert decrypted == message
