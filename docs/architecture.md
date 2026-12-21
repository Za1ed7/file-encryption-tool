# Architecture

## Components

- **GUI layer:** PySimpleGUI collects a text-file path, a password, and an Encrypt/Decrypt action.
- **Key derivation:** `generate_key()` converts the password to UTF-8 and derives 32 bytes with PBKDF2-HMAC-SHA256, then URL-safe Base64 encodes the result.
- **Encryption:** `encrypt_text()` passes UTF-8 plaintext to Fernet and returns an authenticated token.
- **Decryption:** `decrypt_text()` asks Fernet to authenticate and decrypt the token, then decodes the recovered UTF-8 data.
- **File I/O:** `encrypt_file()` writes a sibling `.enc` file; `decrypt_file()` writes a sibling file whose name appends `.dec` to the selected encrypted path.

## Data flow

```text
User selects UTF-8 text file + password
                 |
                 v
         PBKDF2-HMAC-SHA256
       fixed salt / 100,000 rounds
                 |
                 v
         URL-safe Fernet key
                 |
          +------+------+
          |             |
       Encrypt        Decrypt
          |             |
       Fernet         Fernet
          |       authenticate token
          v             v
      .enc token     UTF-8 plaintext
```

Fernet uses AES-128-CBC with PKCS7 padding and HMAC-SHA256 authentication. It creates a random initialization vector for encryption. Fernet tokens should be treated as sensitive ciphertext and stored securely.

## Boundaries

The original design reads the complete text file into memory and is not a streaming file-encryption implementation. It also derives the same key every time the same password is used because the source uses one constant salt. Details are documented in the security review.
