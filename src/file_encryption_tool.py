"""Password-based text-file encryption GUI from the academic implementation.

The key derivation settings intentionally preserve the submitted implementation
for reproducibility. See docs/security-review.md before using this code.
"""

from __future__ import annotations

import base64
import hashlib
from pathlib import Path
from typing import Final

from cryptography.fernet import Fernet

# Preserved from the academic source: this fixed salt is not recommended.
_FIXED_SALT: Final[bytes] = b"\x00" * 16
_PBKDF2_ITERATIONS: Final[int] = 100_000


def generate_key(password: str) -> bytes:
    """Derive a Fernet-compatible key from a password.

    This mirrors the supplied report, including its fixed salt and iteration
    count. It is included as a faithful academic reproduction, not a secure
    default for new applications.
    """
    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if not password:
        raise ValueError("password must not be empty")

    key_material = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        _FIXED_SALT,
        _PBKDF2_ITERATIONS,
        dklen=32,
    )
    return base64.urlsafe_b64encode(key_material)


def encrypt_text(text: str, password: str) -> bytes:
    """Encrypt UTF-8 text and return a Fernet token."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return Fernet(generate_key(password)).encrypt(text.encode("utf-8"))


def decrypt_text(encrypted_text: bytes, password: str) -> str:
    """Authenticate and decrypt a Fernet token as UTF-8 text."""
    if not isinstance(encrypted_text, bytes):
        raise TypeError("encrypted_text must be bytes")
    plaintext = Fernet(generate_key(password)).decrypt(encrypted_text)
    return plaintext.decode("utf-8")


def encrypt_file(input_path: str | Path, password: str) -> Path:
    """Encrypt a UTF-8 text file and write `<source>.enc` beside it."""
    source = Path(input_path)
    text = source.read_text(encoding="utf-8")
    output = Path(f"{source}.enc")
    output.write_bytes(encrypt_text(text, password))
    return output


def decrypt_file(input_path: str | Path, password: str) -> Path:
    """Decrypt a Fernet token and write `<source>.dec` beside it.

    The `.dec` suffix is appended to the selected `.enc` path, matching the
    naming behavior of the supplied implementation.
    """
    source = Path(input_path)
    encrypted = source.read_bytes()
    plaintext = decrypt_text(encrypted, password)
    output = Path(f"{source}.dec")
    output.write_text(plaintext, encoding="utf-8")
    return output


def run_gui() -> None:
    """Start the PySimpleGUI interface (optional UI dependency)."""
    try:
        import PySimpleGUI as sg
    except ImportError as exc:  # pragma: no cover - depends on optional GUI package
        raise RuntimeError(
            "PySimpleGUI is required for the desktop interface. "
            "Install the GUI dependency described in requirements.txt."
        ) from exc

    layout = [
        [sg.Text("Choose a text file to encrypt or decrypt:")],
        [sg.InputText(), sg.FileBrowse()],
        [sg.Text("Password:"), sg.InputText(password_char="*")],
        [sg.Button("Encrypt"), sg.Button("Decrypt"), sg.Button("Exit")],
    ]
    window = sg.Window("File Encryption Tool", layout)

    try:
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Exit"):
                break

            selected_path = values[0]
            password = values[1]
            if not selected_path:
                sg.popup_error("Select a file first.")
                continue
            if not password:
                sg.popup_error("Enter a password.")
                continue

            try:
                if event == "Encrypt":
                    output = encrypt_file(selected_path, password)
                    sg.popup(f"File encrypted: {output.name}")
                elif event == "Decrypt":
                    output = decrypt_file(selected_path, password)
                    sg.popup(f"File decrypted: {output.name}")
            except Exception as exc:
                # The original GUI also reports failures through a popup.
                sg.popup_error(f"Operation failed: {type(exc).__name__}")
    finally:
        window.close()


def main() -> None:
    run_gui()


if __name__ == "__main__":
    main()
