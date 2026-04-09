from cryptography.fernet import Fernet

def generate_key():
    key = Fernet.generate_key()
    return key

if __name__ == "__main__":
    key = generate_key()
    with open("Secret.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated successfully!")
    print("Key:", key.decode())
