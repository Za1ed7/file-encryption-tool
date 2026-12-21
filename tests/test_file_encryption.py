import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from cryptography.fernet import InvalidToken

from src.file_encryption_tool import decrypt_text, encrypt_text, generate_key


class FileEncryptionTests(unittest.TestCase):
    def test_password_derivation_is_compatible_and_deterministic(self):
        # Determinism documents the fixed-salt behavior of the original report.
        self.assertEqual(generate_key("sample-password"), generate_key("sample-password"))

    def test_encrypt_decrypt_round_trip(self):
        message = "Confidential sample text — اختبار"
        token = encrypt_text(message, "correct horse battery staple")
        self.assertNotEqual(token, message.encode("utf-8"))
        self.assertEqual(
            decrypt_text(token, "correct horse battery staple"),
            message,
        )

    def test_wrong_password_is_rejected(self):
        token = encrypt_text("secret", "correct-password")
        with self.assertRaises(InvalidToken):
            decrypt_text(token, "wrong-password")

    def test_tampered_token_is_rejected(self):
        token = encrypt_text("secret", "correct-password")
        tampered = token[:-1] + (b"A" if token[-1:] != b"A" else b"B")
        with self.assertRaises(InvalidToken):
            decrypt_text(tampered, "correct-password")

    def test_empty_password_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_key("")


if __name__ == "__main__":
    unittest.main()
