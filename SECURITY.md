# Security Best Practices: Secrets and Key Management

## 1. Secret / Key Storage
- Never hardcode keys, passwords or API tokens in source code.
- Never commit secrets to Git. Add `.env` and `*.pem` to `.gitignore`.
- Load secrets from environment variables or a secrets manager (AWS Secrets Manager, HashiCorp Vault, Azure Key Vault).
- Store private keys encrypted with a strong passphrase (see `export_keys` in `rsa_signature.py`).
- Restrict file permissions on key files (example: `chmod 600 private.pem`).
- Use a hardware security module (HSM) or cloud KMS for production keys.

## 2. Key Rotation
- Rotate encryption keys regularly (example: every 90 days).
- Rotate immediately if a key is leaked or an employee with access leaves.
- Keep a key ID/version with every ciphertext so old data can still be decrypted.
- Re-encrypt old data with the new key, then retire the old key.
- Use short-lived credentials and tokens wherever possible.

## 3. Algorithm Choices
- AES-256-GCM provides confidentiality and integrity. Always use a fresh random IV (nonce) and never reuse an IV with the same key.
- RSA-2048 (or higher) with PSS padding and SHA-256 for digital signatures.
- bcrypt with a per-password random salt and a work factor of 12 or more for password hashing.
- Never use MD5, SHA-1, DES or plain SHA-256 for passwords.

## 4. Operational Practices
- Apply least privilege: only the services that need a key can access it.
- Enable audit logging for every key access.
- Scan repositories for leaked secrets (GitHub secret scanning, gitleaks).
- Back up keys securely and test recovery.
- Use TLS (HTTPS) for all data in transit.
