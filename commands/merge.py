import os
import pandas
from utils import get_filenames_in_folder, get_file_fullpath, pandas_format_convert, pandas_read

"""
    description: all files into 1 folder
    -> merge on that folder, not listing file seperately
"""
def merge_file(dir_path, output_format='csv', strictMode=False):
    files_path = map(lambda f: get_file_fullpath(dir_path, f), get_filenames_in_folder(dir_path))
    base_column = None
    df_list = []
    for f in files_path:
        df = pandas_read(f)
        if strictMode:
            if base_column == None: base_column = list(df.columns)
            elif list(df.columns) != base_column: raise ValueError(f"ERROR: files with unmatched columns detected !")
        df_list.append(df)
    merged_file = pandas.concat(df_list,ignore_index=True, sort=False)
    output_name = f"merged-file.{output_format}"
    output_path = os.path.join(dir_path, output_name)
    pandas_format_convert(merged_file, output_path)
 

