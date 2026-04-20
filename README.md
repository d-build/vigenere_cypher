# Vigenere Cipher (Python)

A simple Python implementation of the Vigenere cipher for encrypting and decrypting text using a repeating key.

## Formula

- Encryption: `C = (P + K) mod 26`
- Decryption: `P = (C - K) mod 26`

Where `P` is plaintext, `C` is ciphertext, and `K` is key character index (`A=0` to `Z=25`).

## Features

- Encrypts alphabetic text using a repeating key.
- Decrypts ciphertext back to plaintext.
- Preserves non-letter characters (spaces, punctuation).
- Normalizes text and key to uppercase.

## File

- `vigenere_cypher.py`

## Functions

- `generate_key(text, key)`: Repeats the key to match text length.
- `encrypt(plaintext, key)`: Returns encrypted text.
- `decrypt(ciphertext, key)`: Returns decrypted text.

## Run

From the project folder:

```bash
python vigenere_cypher.py
```

## Example (current script)

- Plaintext: `HELLO WORLD`
- Key: `KEY`
- Encrypted: `RIJVS UYVJN`
- Decrypted: `HELLO WORLD`

## Notes

- This is a learning/demo implementation and does not include input validation for empty keys.
- For production use, add validation and tests.
