"""Merge three data files with common variables (columns) 
and different samples (rows) into a single data structure, 
then merge a fourth data file using one of its columns 
as the matching key.

This script is executed from the command line and
accepts the absolute path to the directory containing 
all four files as its sole command line argument. 

author: Victor Baham
"""

import sys
import pandas as pd
import numpy as np
import os
import glob
import re
import plotly.express as px

def merge_all_files(folder_path):
    """This function returns a DataFrame containing all four
    data files merged together and then returns a scatter plot.
    
    First, it gets the absolute path of each file and uses list
    comprehension to place them in one of two lists: the list of
    files containing the variable and sample data, and the list
    of files containing the color data.
    
    Then, it uses pandas to convert each of the three data files 
    into a DataFrame and concatenates them together.

    Finally, this merged DataFrame is further merged with the DataFrame
    representing Color.csv file on the SampleID variable.

    The loc function is used to rearrange the columns in the order
    specified in the challenge description.
    """


    all_files = glob.glob(os.path.join(folder_path,'*.csv'))

    data_names = [d for d in all_files if re.search(r'Data[0-9]*\.csv', d)]
    
    color_name = [c for c in all_files if c.endswith('Color.csv')]

    merged_data = pd.concat([pd.read_csv(data_file) for 
    data_file in data_names], ignore_index=True)

    one_color = pd.concat([pd.read_csv(color) for 
    color in color_name], ignore_index=True)

    swc = pd.merge(merged_data, one_color, on='SampleID')

    # The column rearrangement per challenge instructions occurs in the below line.
    sswc = swc.loc[:,['SampleID', 'Color', 'X', 'Y']]

    sswc.to_csv(os.path.join(folder_path, "Output.csv"), index=False) 

    return swc

def scatter_samples(folder_path, final_df):
    """This function generates
    the scatter plot for ln(Y)
    vs X.

    First, a copy of the DataFrame
    is made to avoid affecting the
    original.

    A new column representing the 
    natural logarithm function
    evaluated at the values of Y
    is then added to the copied
    DataFrame to simplify calculations.

    The colors in the plot are pulled
    from the Color column of the DataFrame.s

    The final result is written to a file
    called Scatter.pdf in the same directory
    provided by the user in the command line.
    """
    df_copy = final_df.copy()
    df_copy['ln(Y)'] = np.log(df_copy['Y'])
    fig = px.scatter(df_copy, x = 'X', y = 'ln(Y)', template = 'plotly_white', title = 'ln(Y) vs X',
    width = 1200, height = 1200)
    fig.update_traces(marker = dict(color=df_copy['Color']), textposition = 'bottom center')
    fig.write_image(os.path.join(folder_path, "Scatter.pdf"))

def main():
    curr_dir = os.environ.get("WORKING_DIRECTORY")
    if len(sys.argv) > 1:
        curr_dir = sys.argv[1]

    new_dir = os.path.abspath(curr_dir)
    os.chdir(new_dir)

    combined_df = merge_all_files(new_dir)
    print("Merged DataFrame successfully generated and stored at " + str(new_dir + os.sep + "Output.csv"))
    scatter_samples(new_dir, combined_df)
    print("Scatter plot successfully generated and stored at " + str(new_dir + os.sep + "Scatter.pdf"))
    os.chdir(curr_dir)

if __name__ == "__main__":
    main()



    

    




