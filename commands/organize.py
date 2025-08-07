import os, re
import os.path as path
from utils import get_filenames_in_folder, is_bulk_renamed

# helper functions
def clean_filenames_file(file_path):
    dirname = path.dirname(file_path)
    fname = path.basename(file_path)
    name, extension = path.splitext(fname)
    name = re.sub(r'[^A-Za-z0-9._-]', '', name)
    nameItems = name.lower().split('-')
    if not nameItems: return
    new_name = nameItems.pop(0)
    for i in nameItems: new_name += i[0].upper() + i[1:]
    new_name += extension
    if new_name != fname: os.rename(file_path, path.join(dirname, new_name))
#######

def clean_filename(input_path):
    """
        input: accept a dir_path
        process: clean the name of all files in the dir (non-recursively)
                or clean the name of a specific file
    """
    if path.isfile(input_path): clean_filenames_file(input_path)
    else: 
        for entry in os.listdir(input_path):
            full_path = path.join(input_path, entry)
            if path.isfile(full_path) and (not entry.startswith('.')):
                clean_filenames_file(full_path)
    
def bulk_rename(dir_path, projectName='noProject', dataType='raw'):
    clean_filename(dir_path)
    filenames = get_filenames_in_folder(dir_path)
    for fname in filenames:
        name, extension = path.splitext(fname)
        if is_bulk_renamed(fname): continue             # if already bulkNamed then skip
        flag = 'renamed' # mark for categorizing files into folder -> pattern = -renamed.
        new_name = f"{projectName.lower()}-{name.lower()}-{dataType.lower()}-{flag}{extension}"
        os.rename(path.join(dir_path, fname), path.join(dir_path, new_name))

def organize_files(dir_path, method='project', searchPattern=''):
    """
        if folder doesnt exist then create them, 
        otherwise move the files into that folder. 
        move those files into that folder 
        and delete them in the current folders, name the folders as well
        required: the files are bulked name
    """
    # methods = [project, dataType]
    files = [f for f in get_filenames_in_folder(dir_path) if is_bulk_renamed(f)]
    output_folder_name = f"{method}-{searchPattern}"
    output_dir_path = path.join(dir_path, output_folder_name)

    target_files = []
    for file in files:
        if searchPattern and searchPattern not in file: continue    # value isnt in this file
        name, _ = path.splitext(file)
        nameItems = name.split('-')                                  
        if len(nameItems) < 4: continue                             # malnamed files checking
        project,_, dataType, _ = nameItems                    
        isMatched = (
            (method == 'project' and searchPattern == project) or
            (method == 'datatype'and searchPattern == dataType)
        )
        if isMatched: target_files.append(file)
    
    if target_files == []: return
    os.makedirs(output_dir_path, exist_ok=True)
    for file in target_files:
        src = path.join(dir_path, file)
        dst = path.join(output_dir_path, file)
        os.rename(src, dst)


