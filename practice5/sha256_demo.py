import hashlib

def sha256_of(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

print("SHA-256 example.txt:", sha256_of("practice5/example.txt"))