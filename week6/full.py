import hashlib, pefile, re, yara

sample = r"./bin-procmon/Procmon64.exe"


def compute_hashes(path: str) -> dict[str, str]:
    algos = ["md5", "sha1", "sha256"]
    output = {}
    for a in algos:
        h = hashlib.new(a)
        with open(path, "rb") as f:
            h.update(f.read())
        output[a] = h.hexdigest()
    return output  # type: ignore


def extract_strings(path: str) -> list[bytes]:
    with open(path, "rb") as f:
        data = f.read()
    return re.findall(rb"[ -~]{4,}", data)


print("Hashes:", compute_hashes(sample))

print("\nStrings:")
print(extract_strings(sample)[:10])

print("\nImports:")
pe = pefile.PE(sample)
for entry in pe.DIRECTORY_ENTRY_IMPORT:  # type: ignore
    print(entry.dll.decode())  # type: ignore

print("\nIOCs:")
decoded = open(sample, "rb").read().decode(errors="ignore")
print("URLs:", re.findall(r"https?://[^\s\"']+", decoded))
print("IPs:", re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", decoded))

print("\nYARA:")
rule = yara.compile(source="""
rule Simple { 
    strings: $s = "http" 
    condition: $s 
}
""")
print(rule.match(sample))  # type: ignore
