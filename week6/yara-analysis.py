import yara

sample = r"./bin-procmon/Procmon64.exe"

rule_source = """ 
rule ContainsHTTP { 
    strings: 
        $s = "http" 
    condition: 
        $s 
} 
"""

rules = yara.compile(source=rule_source)
matches = rules.match(sample)
print(matches)
