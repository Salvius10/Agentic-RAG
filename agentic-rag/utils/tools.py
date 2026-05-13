import re 
from pathlib import Path

NOTES_DIR=(Path(__file__).parents[1]/"notes").resolve()

def list_files(pattern:str='*.md')->list[str]:
    return sorted([str(path.relative_to(NOTES_DIR)) for path in NOTES_DIR.glob(pattern)])


def grep(pattern:str,max_result:int=30)->list[str]:
    rx=re.compile(pattern,re.IGNORECASE)
    hits:list[str]=[]
    for f in sorted(NOTES_DIR.rglob("*.md")):
        for i,line in enumerate(f.read_text().splitlines(),start=1):
            if rx.search(line):
                rel = f.relative_to(NOTES_DIR)
                hits.append(f"{rel}:{i}: {line.strip()}")
                if len(hits)>=max_result:
                    return hits
    return hits

def read_files(path:str)->str:
    target=(NOTES_DIR/path).resolve()
    if not target.is_relative_to(NOTES_DIR):
        raise ValueError(f'Path {path} not found in the directory')
    return target.read_text()