import pefile

sample = r"./bin-procmon/Procmon64.exe"

pe = pefile.PE(sample)

print("Entry Point:", hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))  # type: ignore
print("Image Base:", hex(pe.OPTIONAL_HEADER.ImageBase))  # type: ignore

print("\nImported DLLs and functions:")
for entry in pe.DIRECTORY_ENTRY_IMPORT:  # type: ignore
    print(" ", entry.dll.decode())  # type: ignore
    for imp in entry.imports[:5]:  # type: ignore
        print("     -", imp.name.decode() if imp.name else "None")  # type: ignore
