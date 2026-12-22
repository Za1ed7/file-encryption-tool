# File Encryption Tool

[![Tests](https://github.com/Za1ed7/file-encryption-tool/actions/workflows/tests.yml/badge.svg)](https://github.com/Za1ed7/file-encryption-tool/actions/workflows/tests.yml)
![CI Python](https://img.shields.io/badge/CI%20Python-3.12-blue?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/Za1ed7/file-encryption-tool?label=license)](https://github.com/Za1ed7/file-encryption-tool/blob/main/LICENSE)

**Project author / primary developer: Za1ed7**


A Python desktop prototype for password-based encryption and decryption of **UTF-8 text files**. The project is based on an academic implementation using `cryptography.fernet.Fernet` and a PySimpleGUI interface.

> **Security notice:** this repository preserves the original key-derivation parameters for academic reproducibility. It uses a fixed all-zero salt and 100,000 PBKDF2-HMAC-SHA256 iterations. These settings are not recommended for a new security-sensitive application. Review [`docs/security-review.md`](docs/security-review.md) before use. This is an educational prototype, not a production-ready file-encryption product.

## Features shown in the source report

- Select a text file through a graphical file browser.
- Enter a password in a masked input field.
- Encrypt text and save a Fernet token with the `.enc` suffix.
- Decrypt an encrypted token and save the recovered text with a `.dec` suffix appended to the selected encrypted filename.
- Display success and error notifications.

## Cryptographic design in the submitted implementation

1. Derive a 32-byte key from the password with PBKDF2-HMAC-SHA256.
2. Base64-url encode the derived key for Fernet.
3. Use Fernet to encrypt and authenticate the text.
4. Verify the Fernet token before returning plaintext.

Fernet itself uses AES-128-CBC with PKCS7 padding and HMAC-SHA256 authentication. It is an authenticated symmetric-encryption construction; it is not AES-256. See the [Fernet documentation](https://cryptography.io/en/stable/fernet/).

## Project layout

```text
src/file_encryption_tool.py   # Refactored, import-safe rendering of the reported logic
 tests/test_file_encryption.py # Core encryption/decryption tests
 docs/architecture.md         # Data flow and application structure
 docs/implementation-report.md# Summary of the supplied report
 docs/security-review.md      # Limitations and recommended remediation
 docs/source-provenance.md    # Scope and sanitization notes
 docs/evidence/               # Selected, sanitized report screenshots
```

## Requirements and running

- Python 3.10+
- `cryptography`
- `PySimpleGUI` 6+ for the desktop interface

Install dependencies in a virtual environment:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Launch the GUI:

```bash
python -m src.file_encryption_tool
```

Run the cryptographic helper tests (the GUI package is not required for these tests):

```bash
python -m unittest discover -s tests -v
```

## Evidence

The `docs/evidence/` folder contains the workflow diagram, initial GUI, encryption/decryption confirmation windows, sample encrypted/decrypted output, and a wrong-password error screenshot. Machine-specific file paths and the source report's file-browser listing were excluded or redacted.

## Scope and limitations

- The demonstrated program is for text files; it reads and writes complete text content in memory.
- Large-file streaming is not implemented. Fernet requires the complete message to be available in memory.
- The original fixed salt and low iteration count are intentionally preserved to document the academic implementation, not endorsed as secure defaults.
- The source report describes the decrypted output as a `.dec` file, while the shown implementation appends `.dec` to the selected `.enc` filename (for example, `notes.txt.enc.dec`).

See the documentation in `docs/` for the detailed review.
