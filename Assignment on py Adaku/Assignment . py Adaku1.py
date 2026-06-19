# Exercise 1 — Your Name, Your Cipher

full_name = "Ejiofor Adaku"
first_name = full_name.split()[0]
shift = len(first_name)

def encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr(((ord(ch) - base + shift) % 26) + base)
        else:
            result += ch
    return result

def decrypt(text, shift):
    return encrypt(text, 26 - (shift % 26))

encrypted = encrypt(full_name, shift)
decrypted = decrypt(encrypted, shift)

print("My full name is :" , {full_name})
print(f"Shift by: {shift} (length of '{first_name}')")
print("Encrypted :", {encrypted})
print("Decrypted :", {decrypted})