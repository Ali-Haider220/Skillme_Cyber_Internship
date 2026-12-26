import hashlib
import os

def hash_file(path):
    
    try:
        sha256 = hashlib.sha256()
        file = open(path, "rb")

        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

        file.close()
        return sha256.hexdigest()
    
    except FileNotFoundError:
        print(path, "File doesn't exsit")
        return None

    except PermissionError:
        print(path, "Permission denied")
        return None
    
for name in os.listdir("test_folder"):
    path = os.path.join("test_folder", name)
    
    print(name, " = ", hash_file(path))

print(hash_file("test_folder/abc.txt"))