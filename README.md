# crypto-security-utils

Python scripts demonstrating core cryptography and secure authentication practices (RabTech Cybersecurity Internship, Task 05).

## Contents

| File | Description |
|------|-------------|
| `aes_encryption.py` | AES-256-GCM authenticated encryption/decryption with a random IV |
| `rsa_signature.py` | RSA 2048-bit key pair generation, digital signing and verification |
| `password_hash.py` | bcrypt password hashing with salt and work factor |
| `SECURITY.md` | Best practices for secret/key storage and rotation |
| `requirements.txt` | Python dependencies |

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python aes_encryption.py
python rsa_signature.py
python password_hash.py
```

## Expected output

- `aes_encryption.py`: prints the encrypted hex and the decrypted original message.
- `rsa_signature.py`: prints `Signature valid: True` and `Tampered message valid: False`.
- `password_hash.py`: prints a bcrypt hash, `Correct password: True` and `Wrong password: False`.

## Security documentation

See [SECURITY.md](SECURITY.md) for key storage and rotation best practices.

## Disclaimer

For educational purposes. Never hardcode real secrets in code.
