import re

sample = r"./bin-procmon/Procmon64.exe"


def extract_strings(path: str) -> list[bytes]:
    with open(path, "rb") as f:
        data = f.read()
    pattern = rb"[ -~]{4,}"
    return re.findall(pattern, data)


strings = extract_strings(sample)

for s in strings[:20]:
    print(s.decode(errors="ignore"))
