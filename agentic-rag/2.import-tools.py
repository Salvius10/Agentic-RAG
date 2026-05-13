from utils.tools import read_files,list_files,grep

print("Implementation of list_files")
for f in list_files():
    print(f" {f}")


print('Grep for "connection pool"')
for i in grep('connection pool'):
    print(i,' ')


print("Read Files")
print("\nFirst 200 chars of 04-architecture-decisions.md:")
print(read_files('04-architecture-decisions.md')[:200])
