"""Generate summary statistics  from
a csv file supplied as a command line 
argument. These statistics include: number 
of observations, mean of Y, and standard deviation
of Y. 

The other two command line arguments are a list of
colors and the name of output file. 

The list of colors is entered as a comma separated
list: [c1,c2,...,cn]

author: Victor Baham
"""

import pandas as pd
import numpy as np
import os
from os import path
import argparse
from io import StringIO

def get_args():
    """This function retrieves all three
    command line arguments for later processing
    in the summarize function.
    """
    parser = argparse.ArgumentParser(
        description="Generate descriptive statistics of data in given csv file.")
    parser.add_argument("-f", "--input_file", 
                        type=str, required=True,
                        help="Absolute path to Output.csv generated from task_1.py")
    parser.add_argument("-c", "--color_list", 
                        type=str, required=True,
                        nargs='*',
                        help="List of colors selected from those present inColors.csv")
    parser.add_argument("-o", "--output_name", 
                        type=str, required=True,
                        help="Name of output file")
    return parser.parse_args()

def summarize(input_pth, col_list, output_file):
    """This function creates a DataFrame object from
    Output.csv if the absolute path to the file is valid 
    and removes all rows where the color
    does not exist in the user-provided list.

    It also constructs the absolute path to the output
    file using the input_file path and the output_file
    name.

    To compare the Color column of the DataFrame with 
    the user-provided list of colors, the function 
    isolates this column and converts it to a list
    before reintegrating it into the DataFrame.
    This allows for str-str comparisons.

    Then, it uses the pandas describe() function to get
    the desired statistics.

    Finally, the function reduces the extraneous columns
    not requested by using loc again.
    """

    base_of_path = str.replace(input_pth, "Output.csv", "")
    path_for_out = base_of_path + os.sep + output_file


    if not path.exists(input_pth):
        print("Please either execute task_1.py before attempting to use this script or enter a valid absolute path.")
    else:
        full_df = pd.read_csv(input_pth)
        col_strings = full_df['Color'].tolist()
        full_df['Color'] = col_strings
       
        nxt_df = full_df.loc[full_df['Color'].apply(str).isin(col_list),:]

        fin_df = nxt_df.groupby('Color')['Y'].describe()
        fin_df = fin_df.drop(columns=['min','25%','50%','75%','max'])
        fin_df = fin_df.rename(columns={'count': 'Number of Observations', 'mean': 'Mean of Y', 
        'std': 'Standard Deviation of Y'})
        fin_df.to_csv(path_for_out)

def main():
    args = get_args()
    path_to_in = args.input_file
    your_colors = args.color_list
    out_fl = args.output_name

    for yc in your_colors:
        yc.replace('[','')
        yc.replace(']','')
        yc.strip()
    
    summarize(path_to_in, your_colors, out_fl)

if __name__ == "__main__":
    main()