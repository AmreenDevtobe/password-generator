import random
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print(f"\nGenerated Password: {password}")

if length >= 12:
    print("Strength: Strong 🔥")
elif length >= 8:
    print("Strength: Medium ⚡")
else:
    print("Strength: Weak ❌")