import os, hashlib
from pathlib import Path

"""
/data
├── A/
│   ├── A1/
│   │   └── a1.txt
│   └── A2/
│       └── a2.txt
└── B/
    └── b.txt

DIR: data/A/A1, DIRS: [], FILES: ['a1.txt']
DIR: data/A/A2, DIRS: [], FILES: ['a2.txt']
DIR: data/A, DIRS: ['A1', 'A2'], FILES: []
DIR: data/B, DIRS: [], FILES: ['b.txt']
DIR: data, DIRS: ['A', 'B'], FILES: []
"""

## HELPER FUNCTIONS
def hash_file(file_path, chunk_size=8192):
    h = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                h.update(chunk)
    except Exception as e:
        print(f"Error hashing {file_path}: {e}")
        return None
    return h.hexdigest()  

def find_duplicated_files(dir_path):
    hashes = {}
    duplicates = []
    for current_dir, _, file_list in os.walk(dir_path, topdown=False):
        if file_list == []: continue
        for f in file_list:
            full_path = os.path.join(current_dir, f)
            hashed_file = hash_file(full_path)
            if not hashed_file: continue
            if hashed_file in hashes: duplicates.append((full_path, hashes[hashed_file])) # (path of the duplicate, orginal)
            else: hashes[hashed_file] = full_path
    return duplicates

def get_empty_dir(dir_path):
    empty_dir_list = []
    for entry in os.listdir(dir_path):
        full_path = os.path.join(dir_path, entry)
        if os.path.isdir(full_path) and os.listdir(full_path) == []:
            empty_dir_list.append(full_path)
    return empty_dir_list

def get_empty_files(dir_path):
    empty_file_list = []
    dir_path = Path(dir_path)
    for entry in dir_path.iterdir():
        if entry.is_file() and entry.stat().st_size == 0: empty_file_list.append(str(entry))
    return empty_file_list
    
## MAIN FUNCTIONS

def remove_empty_folder(empty_dir_list):
    """
        recursively traverse the given dir_path and get all empty folders
        ask to confirm 
        delete
    """
    for dir in empty_dir_list:
        try:
            os.rmdir(dir)
        except Exception as err: print(err)
    return len(empty_dir_list) # return number of empty dirs got deleted

def remove_empty_file(empty_file_list):
    for file in empty_file_list:
        os.remove(file)

def remove_duplicated_files(dir_path):
    duplicates = find_duplicated_files(dir_path)
    if not duplicates: return print("No duplicates found.")
    print(duplicates)
    for dup, _ in duplicates:
        try:
            os.remove(dup)
        except Exception as e:
            print(f"Failed to delete {dup}: {e}")



