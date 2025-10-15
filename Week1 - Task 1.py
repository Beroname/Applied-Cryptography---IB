def decrypt_caesar(text, shift):
    result = ''
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result

ciphertext = "Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu."

print("Brute force Caesar cipher:")
for shift in range(26):
    plaintext = decrypt_caesar(ciphertext, shift)
    print(f"Shift {shift}: {plaintext}")

print("\nCorrect decryption (shift 14):")
correct = decrypt_caesar(ciphertext, 14)
print(correct)
print("Result: 'The Quick Brown Fox Jumps Over The Lazy Dog.'")