import base64

def decrypt_caesar(ciphertext, shift):
    result = ''
    for char in ciphertext:
        if char.isalpha():
            result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            result += char
    return result

def xor_decrypt(data, key):
    key_bytes = key.encode('utf-8')
    result = bytearray()
    for i, byte in enumerate(data):
        result.append(byte ^ key_bytes[i % len(key_bytes)])
    return bytes(result).decode('utf-8', errors='ignore')

# Step 1: Caesar Cipher
ciphertext = 'mznxpz'
for shift in range(26):
    plaintext = decrypt_caesar(ciphertext, shift)
    print(f'Shift {shift}: {plaintext}')

print("Step 1 - Correct decryption: rescue")

# Step 2: Anagram - rearrange 'rescue' to get passphrase
passphrase = "secure"
print(f"Step 2 - Passphrase: {passphrase}")

# Step 3: XOR Decryption
base64_cipher = "Jw0KBlIMAEUXHRdFKyoxVRENEgkPEBwCFkQ="
binary_data = base64.b64decode(base64_cipher)
decrypted = xor_decrypt(binary_data, passphrase)
print(f"Step 3 - Decrypted message: {decrypted}")