import subprocess
import hashlib

password = input("Enter password: ")

user_input = input("Enter name: ")
subprocess.run(["echo", user_input])

hash = hashlib.sha256(b"password").hexdigest()

print("Done securely")