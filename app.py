import os

# Insecure: hardcoded password
password = "admin123"

# Insecure: command injection
user_input = input("Enter name: ")
os.system("echo " + user_input)

# Insecure: weak hashing
import hashlib
hash = hashlib.md5(b"password").hexdigest()

print("Done")
