import hashlib


def compute_hash(path: str, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


# ./bin-procmon/Procmon64.exe
# build a path to the file you want to hash and pass it to the compute_hash function along with the desired algorithm (md5, sha1, sha256)
sample = r"./bin-procmon/Procmon64.exe"

print("MD5:   ", compute_hash(sample, "md5"))
print("SHA1:  ", compute_hash(sample, "sha1"))
print("SHA256:", compute_hash(sample, "sha256"))
