import re
from pathlib import Path

NOTES_DIR=(Path(__file__).parent.parent/"notes").resolve()

#list files

#print(NOTES_DIR)

#paths=sorted(NOTES_DIR.glob("*.md"))
#print(paths[:3])

#relative_paths=[str(path.relative_to(NOTES_DIR)) for path in paths]
#print(relative_paths[:3])


def list_files(pattern:str="*.md")->list[str]:
    return sorted([str(path.relative_to(NOTES_DIR)) for path in NOTES_DIR.glob(pattern)])

#print(list_files())

#grep
pattern="connection pool"
rx=re.compile(pattern,re.IGNORECASE)
r=rx.search("This string contains connection pool")
if r:
    print("Match Found")
r=rx.search("This string does not contain the pattern")
if not r:
    print("No match")


file = NOTES_DIR / "02-billing-runbook.md"
text=file.read_text()
lines=text.splitlines()
one_file_hits=[]

for i,line in enumerate(lines,start=1):
    if rx.search(line):
        rel = file.relative_to(NOTES_DIR)
        one_file_hits.append(f"{rel}:{i}: {line.strip()}")

#print(one_file_hits)
#print(len(one_file_hits))


def grep(pattern:str,max_results:int=30)->list[str]:
    rx=re.compile(pattern,re.IGNORECASE)
    hits:list[str]=[]
    for files in sorted(NOTES_DIR.rglob("*.md")):
        for i,line in enumerate(files.read_text().splitlines(),start=1):
            if rx.search(line):
                relative=files.relative_to(NOTES_DIR)
                hits.append(f"{relative}:{i}: {line.strip()}")
                if len(hits)>=max_results:
                    return hits
    return hits

print(len(grep("connection pool")))


#read file

print("\n1. Resolve the requested path:")
requested = "04-architecture-decisions.md"
target = (NOTES_DIR / requested).resolve()
print(target)

print("\n2. Check that it stayed inside notes/:")
print(target.is_relative_to(NOTES_DIR))

#print("\n3. Read the text:")
#print(target.read_text()[:200])

def read_file(path:str)->str:
    target=(NOTES_DIR/path).resolve()
    if not target.is_relative_to(NOTES_DIR):
        raise ValueError(f"Path {path} is outside the notes directory")
    return target.read_text()

print(read_file("04-architecture-decisions.md")[:200])

