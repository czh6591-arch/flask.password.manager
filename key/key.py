# The `import secrets` statement is importing the `secrets` module, which provides functions for
# generating secure random numbers. This module is used to generate a random key for encryption.
import secrets
import os
from cryptography.fernet import Fernet

# `key = Fernet.generate_key()` is generating a new key for the Fernet encryption algorithm. Fernet is
# a symmetric encryption algorithm that uses the AES encryption algorithm in CBC mode with a 128-bit
# key. 
key = Fernet.generate_key()

# Get the current directory
current_dir = os.path.dirname(os.path.abspath(__file__))
key_path = os.path.join(current_dir, "Secret.key")

# Write the key to a file
with open(key_path, "wb") as key_file:
    key_file.write(key)

# Print the key to the console so the user can copy it
print("Generated key:", key.decode('utf-8'))
