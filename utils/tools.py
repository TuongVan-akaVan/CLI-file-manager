import os
from pathlib import Path
import pandas

def get_filenames_in_folder(dir_path):
    res = []
    for f in os.listdir(dir_path):
        full_path = os.path.join(dir_path, f)
        if os.path.isfile(full_path) and (not f.startswith('.')):
            res.append(f)
    return res

def is_bulk_renamed(fname): 
    tag = '-renamed.'
    if tag in fname: return True
    return False

def get_file_fullpath(folder_path, fname) -> str: return os.path.join(folder_path, fname)

def pandas_read(fpath) -> pandas.DataFrame:
    """
        read input file and return pandas DataFrame
    """
    df = None
    fpath = Path(fpath)
    fextension = fpath.suffix
    if fextension == '.csv': df = pandas.read_csv(fpath)
    elif fextension == '.json': df = pandas.read_json(fpath)
    elif fextension in ['.xlsx', '.xls']: df = pandas.read_excel(fpath)
    elif fextension == '.txt': df = pandas.read_csv(fpath, delimiter=None, engine='python')
    else: raise Exception(f"Unsupported format")
    return df

def pandas_format_convert(df, output_path) -> None:
    """
        convert dataframe to desired format and place new file into output_path
    """
    output_path = Path(output_path)
    output_extension = output_path.suffix
    if output_extension == '.csv': 
        df.to_csv(output_path, index=False)

    elif output_extension == '.json': df.to_json(output_path, orient='records', indent=2)
    elif output_extension in ['xlsx', 'xls']: df.to_excel(output_path, index=False)
    elif output_extension == '.txt': df.to_csv(output_path, index=False, sep='\t')
    else: raise ValueError("unsupported format")