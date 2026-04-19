import os
from cryptography.fernet import Fernet

key = Fernet.generate_key()

key_dir = os.path.dirname(os.path.abspath(__file__))
key_path = os.path.join(key_dir, "Secret.key")

with open(key_path, "wb") as key_file:
    key_file.write(key)

print("=" * 60)
print("Key generated successfully!")
print("=" * 60)
print(f"Key saved to: {key_path}")
print("=" * 60)
print("Your SECRET_KEY (copy this to .env file):")
print(f"SECRET_KEY=\"{key.decode()}\"")
print("=" * 60)
