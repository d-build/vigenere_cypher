# Vigenère Cipher: C = (P + K) % 26, P = (C - K) % 26

def generate_key(text, key):
    key = list(key)
    for i in range(len(text) - len(key)):
        key.append(key[i % len(key)])  # repeat key
    return "".join(key)


def encrypt(plaintext, key):
    plaintext = plaintext.upper()
    key = generate_key(plaintext, key.upper())
    cipher_text = ""

    for p, k in zip(plaintext, key):
        if p.isalpha():
            c = (ord(p) + ord(k) - 2 * ord('A')) % 26  # encryption
            cipher_text += chr(c + ord('A'))
        else:
            cipher_text += p

    return cipher_text


def decrypt(ciphertext, key):
    ciphertext = ciphertext.upper()
    key = generate_key(ciphertext, key.upper())
    plain_text = ""

    for c, k in zip(ciphertext, key):
        if c.isalpha():
            p = (ord(c) - ord(k)) % 26  # decryption
            plain_text += chr(p + ord('A'))
        else:
            plain_text += c

    return plain_text


# Example usage
text = "HELLO WORLD"
key = "KEY"

enc = encrypt(text, key)
dec = decrypt(enc, key)

print("Plaintext :", text)
print("Key       :", key)
print("Encrypted :", enc)
print("Decrypted :", dec)