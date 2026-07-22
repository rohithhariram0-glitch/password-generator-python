import random
import string
length = int(input("password length:"))
characters = string.ascii_letters+string.digits+string.punctuation
password = ""
for i in range(length):
    password += random.choice(characters)
print("\nGenerate password:")
print(password)
