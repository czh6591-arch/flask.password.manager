# The `import secrets` statement is importing the `secrets` module, which provides functions for
# generating secure random numbers. This module is used to generate a random key for encryption.
import os
from cryptography.fernet import Fernet

# `key = Fernet.generate_key()` is generating a new key for the Fernet encryption algorithm. Fernet is
# a symmetric encryption algorithm that uses the AES encryption algorithm in CBC mode with a 128-bit
# key. 
key = Fernet.generate_key()

# The code `with open("app/Secret.key", "wb") as key_file: key_file.write(key)` is opening a file
# named "Secret.key" in binary write mode ("wb"). It then writes the contents of the `key` variable to
# the file. The `with` statement ensures that the file is properly closed after the write operation is
# complete.
# 获取当前脚本所在目录的上级目录（项目根目录）
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)

# 确保 key 目录存在
key_dir = os.path.join(project_root, 'key')
os.makedirs(key_dir, exist_ok=True)

# 将密钥写入 key/Secret.key 文件
key_path = os.path.join(key_dir, 'Secret.key')
with open(key_path, 'wb') as key_file:
    key_file.write(key)

print(f"密钥已生成并保存到: {key_path}")
print(f"密钥内容: {key.decode('utf-8')}")
