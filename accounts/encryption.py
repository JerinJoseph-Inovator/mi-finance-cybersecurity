from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path


KEY_PATH = Path.home() / ".config/mi-finance/fernet.key"


def get_cipher():
    if not KEY_PATH.exists():
        raise FileNotFoundError(
            "Encryption key not found. Generate it first."
        )

    return Fernet(KEY_PATH.read_bytes())


def encrypt_iban(iban):
    cipher = get_cipher()
    return cipher.encrypt(iban.encode()).decode()


def decrypt_iban(encrypted_iban):
    cipher = get_cipher()
    return cipher.decrypt(encrypted_iban.encode()).decode()


def is_encrypted(value):
    try:
        decrypt_iban(value)
        return True
    except InvalidToken:
        # Valid key, but this value is not ciphertext for that key.
        return False

def verify_encryption_key():
    test_value = "mi-finance-key-verification"
    encrypted = encrypt_iban(test_value)
    decrypted = decrypt_iban(encrypted)

    if decrypted != test_value:
        raise ValueError("Encryption key verification failed.")