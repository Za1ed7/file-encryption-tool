# Implementation report summary

## Project objective

The supplied academic report describes a small desktop application for encrypting and decrypting text files using a password. The objective is to demonstrate practical use of a cryptographic library to protect file contents.

## Technology choices recorded in the report

- Python for the application logic.
- PySimpleGUI for the graphical interface.
- `cryptography` and `Fernet` for authenticated symmetric encryption.
- PBKDF2-HMAC-SHA256 to derive the Fernet key from the user's password.

## Workflow

1. Open the application.
2. Select a text file with the file browser.
3. Enter a password.
4. Select Encrypt to produce a `.enc` token, or select an existing encrypted token and choose Decrypt.
5. The program displays a success or error notification.

## Demonstrated evidence

The source report includes a workflow chart, the initial GUI, file selection, encryption/decryption confirmation dialogs, encrypted and decrypted sample content, and an error dialog for an incorrect password. Selected evidence is preserved in `evidence/`; screenshots exposing local paths or unrelated directory listings were not included unchanged.

## Important interpretation

The report refers to Fernet as a secure file-encryption mechanism. Fernet provides authenticated encryption for complete messages, but the submitted implementation has a fixed salt, a 100,000-iteration PBKDF2 setting, and whole-file memory processing. These limitations mean the project should be presented as an educational prototype, not a production file-encryption system.
