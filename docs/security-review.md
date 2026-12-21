# Security review

This review describes the implementation shown in the supplied report and appendix. It does not claim that the prototype has undergone an independent security audit.

## Findings

### High: fixed salt in password-based key derivation

The source sets the PBKDF2 salt to `b'\x00' * 16` for every password and every file. A salt should be randomly generated per encrypted file and stored alongside the ciphertext (it is not secret). With a fixed salt, identical passwords always derive the same Fernet key, and attackers can reuse precomputed work across files using the same parameters.

**Recommendation:** generate a fresh random salt for each file, store it in a versioned file header, and use that stored salt during decryption.

### High: password-guessing cost is dated

The source uses 100,000 PBKDF2-HMAC-SHA256 iterations. OWASP's current Password Storage Cheat Sheet lists 600,000 iterations for PBKDF2-HMAC-SHA256 in its FIPS-oriented recommendation. This is a useful modern comparison point, though password-based encryption needs its own threat-model and performance assessment.

**Recommendation:** prefer Argon2id where the deployment environment permits; otherwise benchmark an appropriately high PBKDF2 work factor on supported devices. The salt must be unique regardless of the KDF.

### Medium: text-only handling and full-memory processing

The GUI opens the input as text and converts it to UTF-8. It is not a general binary-file encryptor. The whole plaintext and token are loaded in memory. Fernet documentation notes that it is intended for data that fits in memory and is generally unsuitable for very large files.

**Recommendation:** either clearly restrict the product to small UTF-8 text files or design and review a chunked file-encryption format with authenticated records and a safe finalization protocol.

### Medium: output-file overwrite behavior

The code writes output files using normal write mode. If a target output filename already exists, it may be overwritten without a separate confirmation step.

**Recommendation:** refuse to overwrite by default or require explicit user confirmation, and write through a temporary file before atomically replacing the destination.

### Medium: output naming can be confusing

Decryption appends `.dec` to the full input path. Selecting `notes.txt.enc` therefore produces `notes.txt.enc.dec`, despite the report describing a `.dec` output extension.

**Recommendation:** define and test a clear naming policy, such as replacing `.enc` with `.dec`.

### Low: broad exception handling

The GUI catches broad exceptions. This prevents a crash in common failure cases but can hide programming errors and makes errors difficult to diagnose.

**Recommendation:** handle expected exceptions separately, including `InvalidToken`, file-access errors, and Unicode decoding errors. Log diagnostic details without exposing sensitive data in user-facing messages.

## Positive security properties

- Fernet authenticates ciphertext and rejects invalid or modified tokens before returning plaintext.
- Fernet uses AES-128-CBC with PKCS7 padding and HMAC-SHA256 authentication.
- The source UI masks the password input field.

## References

- [Fernet documentation](https://cryptography.io/en/stable/fernet/)
- [Using passwords with Fernet](https://cryptography.io/en/latest/fernet/)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
