# The `import secrets` statement is importing the `secrets` module, which provides functions for
# generating secure random numbers. This module is used to generate a random key for encryption.
import secrets
import os
from cryptography.fernet import Fernet

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))
print("Script directory:", script_dir)

# `key = Fernet.generate_key()` is generating a new key for the Fernet encryption algorithm. Fernet is
# a symmetric encryption algorithm that uses the AES encryption algorithm in CBC mode with a 128-bit
# key. 
key = Fernet.generate_key()
print("Generated key:", key)

# The code is opening a file named "Secret.key" in binary write mode ("wb") in the same directory as the script.
# It then writes the contents of the `key` variable to the file. The `with` statement ensures that the file
# is properly closed after the write operation is complete.
try:
    key_file_path = os.path.join(script_dir, "Secret.key")
    with open(key_file_path, "wb") as key_file:
        key_file.write(key)
    print(f"Key file created successfully at: {key_file_path}")
except Exception as e:
    print(f"Error creating key file: {e}")
