from pathlib import Path
from utils import pandas_format_convert, pandas_read

def convert_file(input_path, output_format):
    input_path = Path(input_path)
    if not input_path.is_file(): raise ValueError(f"the given path is not a file")
    parent = input_path.parent
    output_path = parent / f"{input_path.stem}.{output_format}"
    # determine output format
    output_format = output_format.lower()
    #read input file
    df = pandas_read(input_path)
    # write output file
    pandas_format_convert(df, output_path) 


