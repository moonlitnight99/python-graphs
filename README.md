# Instructions

## Initialization

Download the latest Python distribution. Then, download
the latest version of Miniconda.

## Open the terminal to the root folder of the project

This can be done using `cd [folder]` to enter a folder, 
and `cd ..` to go back up a folder. The folder structure 
is the same as in a visual file explorer.

## Start the Conda python environment

Run the following commands in the command line:
1. `conda create --file environment.yaml`
2. `conda activate python-graphs`

## Using your own data

Place your data as an .xlsx file in the `graphs` folder, and 
update the `input_file_path` variable at the top of the 
`MatPlotLibGraph.py` script to the name of your data file.

## Design your graph

Use the `graphs` value at the top of the `MatPlotLibGraph.py` file 
to describe the graph you want to create.

Current functionality allows multiple graphs, data plots, and 
line of best fits, with various data visualization options.

Please see the documentation at the top of each data_class file 
for additional information and a full list of options.

## Run the script and create your graph

`conda run -n python-graphs -- python ./MatPlotLibGraph.py`