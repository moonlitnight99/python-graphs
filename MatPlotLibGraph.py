import sys
import locale

import numpy as np
import openpyxl as pyxl

from matplotlib import pyplot as plt
from data_classes.DataOptions import DataOptions
from data_classes.GraphData import GraphData
from data_classes.PlotPointSet import PlotPointSet
from data_classes.LineOfBestFit import LineOfBestFit
from openpyxl.worksheet.worksheet import Worksheet
from scipy import stats

input_file_path = "./graphs/Example.xlsx"

# Example Graphs
# Close the first graph and the second graph is shown after.
graphs = [
    GraphData(
        graph_title="Example - Multiple Data Plots",
        x_title="X Title",
        y_title="Y Title",
        data_sets=[
            PlotPointSet(
                x_column=1,
                x_rows=(2,8),
                xerr_column=2,
                xerr_rows=(2,8),
                y_column=3,
                y_rows=(2,8),
                yerr_column=4,
                yerr_rows=(2,8),
                data_options=DataOptions(data_color="red", data_error_color="green"),
            ),
            PlotPointSet(
                x_column=1,
                x_rows=(10,16),
                y_column=3,
                y_rows=(10,16),
            ),
        ]
    ),
    GraphData(
        graph_title="Example - Line of Best Fit",
        x_title="X Title",
        y_title="Y Title",
        data_sets=[
            LineOfBestFit(
                x_column=1,
                x_rows=(2,8),
                xerr_column=2,
                xerr_rows=(2,8),
                y_column=3,
                y_rows=(2,8),
                yerr_column=4,
                yerr_rows=(2,8),
                data_options=DataOptions(
                    line_color="blue",
                    data_color="purple",
                    data_format="s",
                    data_error_capsize=2
                ),
            ),
        ]
    ),
]


def append_worksheet_cell(
        cell: Worksheet,
        axis_list: list[float | int],
        graph_data: GraphData,
        data_plot_num: int,
):
    """
    This function converts data in an Excel worksheet 'cell' into a decimal and adds it to the list of values on an axis.

    Basic error handling prevents cells that are not
    """

    try:
        axis_list.append(float(cell.value))
    except (TypeError, ValueError):
        if not cell.value or not cell.value.strip():
            print(f"An empty data cell was selected for graphing in graph '{graph_data.graph_title}'")
            print(f"The empty cell is in data plot '{data_plot_num + 1}'")
            print("Please validate all selected cells contain data in the format of a number or decimal.")
            print("This is a critical error. Exiting script.")
            sys.exit(0)
        else:
            try:
                axis_list.append(locale.atof(cell.value.replace(',', '.')))
            except (TypeError, ValueError):
                print(f"A data cell containing invalid data was selected for graphing in graph '{graph_data.graph_title}'")
                print(f"The invalid data cell is in data plot '{data_plot_num + 1}'")
                print(f"Invalid data: {cell.value}")
                print("Please validate all selected cells contain data in the format of a number or decimal.")
                print("This is a critical error. Exiting script.")
                sys.exit(0)



def read_graph_axes(
        sheet: Worksheet,
        graph_data: GraphData,
):
    """Read data for all graph axes and their errors if defined

    This creates the list of axis values for the x and y axes. If the error
    values for either the x or y axes are defined, the list of values for
    that axis' errors is also created. The axis lists are stored
    in the GraphData object.

    :param sheet: The Worksheet object for the input file path.
    :param graph_data: The information used to create one graph.
    :return: void
    """

    for data_plot_num, data_plot in enumerate(graph_data.data_sets):
        data_plot.x_axis = []
        for row in range(data_plot.x_rows[0], data_plot.x_rows[1] + 1):
            cell = sheet.cell(row=row, column=data_plot.x_column)
            append_worksheet_cell(cell, data_plot.x_axis, graph_data, data_plot_num)

        data_plot.y_axis = []
        for row in range(data_plot.y_rows[0], data_plot.y_rows[1] + 1):
            cell = sheet.cell(row=row, column=data_plot.y_column)
            append_worksheet_cell(cell, data_plot.y_axis, graph_data, data_plot_num)

        if data_plot.xerr_column and data_plot.xerr_rows is not None:
            data_plot.xerr_axis = []
            for row in range(data_plot.xerr_rows[0], data_plot.xerr_rows[1] + 1):
                cell = sheet.cell(row=row, column=data_plot.xerr_column)
                append_worksheet_cell(cell, data_plot.xerr_axis, graph_data, data_plot_num)

        if data_plot.yerr_column and data_plot.yerr_rows is not None:
            data_plot.yerr_axis = []
            for row in range(data_plot.yerr_rows[0], data_plot.yerr_rows[1] + 1):
                cell = sheet.cell(row=row, column=data_plot.yerr_column)
                append_worksheet_cell(cell, data_plot.yerr_axis, graph_data, data_plot_num)


def create_graph(
        graph: GraphData
):
    """Turns a GraphData object into a graph

    The graph pops up in a separate window when this
    method is called.

    :param graph: The information used to create one graph.
    :return: void
    """

    for data_set in graph.data_sets:

        if isinstance(data_set, PlotPointSet):
            # Plotting data points with error bars
            plt.errorbar(
                x=data_set.x_axis,
                y=data_set.y_axis,
                xerr=getattr(data_set, 'xerr_axis', None),
                yerr=getattr(data_set, 'yerr_axis', None),
                fmt=data_set.data_options.data_format,
                color=data_set.data_options.data_color,
                ecolor=data_set.data_options.data_error_color,
                capsize=data_set.data_options.data_error_capsize,
                alpha=data_set.data_options.data_alpha,
            )

        if isinstance(data_set, LineOfBestFit):
            res = stats.linregress(data_set.x_axis, data_set.y_axis)

            # Fit a trend line (default degree: 1 [linear])
            coefficients = np.polyfit(
                data_set.x_axis,
                data_set.y_axis,
                data_set.data_options.line_degree
            )
            polynomial = np.poly1d(coefficients)

            # Generate y-values for the best fit line
            polynomial_values = polynomial(data_set.x_axis)

            # Plot the line of best fit
            plt.plot(
                data_set.x_axis,
                polynomial_values,
                color=data_set.data_options.line_color,
                label=f"{data_set.line_label + ": " if data_set.line_label != '' else ''}y = {res.slope:f}x + {res.intercept:f}   (R² = {res.rvalue ** 2:.3f})"
            )
            plt.legend()

    # Invert x or y axes
    if graph.invert_x_axis:
        plt.gca().invert_xaxis()
    if graph.invert_y_axis:
        plt.gca().invert_yaxis()

    # Finish the graph and display
    plt.xlabel(graph.x_title)
    plt.ylabel(graph.y_title)
    plt.title(graph.graph_title)
    plt.show()


def data_validation_checks():
    """
    This function runs validation checks for the graph data defined by the user.

    :return: True if data checks passed, False if data validation issues were detected.
    """

    _data_check_passed = True
    for graph_number, graph in enumerate(graphs):
        for data_set_number, data_set in enumerate(graph.data_sets):
            _x_rows_count = data_set.x_rows[1] + 1 - data_set.x_rows[0]
            _y_rows_count = data_set.y_rows[1] + 1 - data_set.y_rows[0]
            _xerr_rows_count = data_set.xerr_rows[1] + 1 - data_set.xerr_rows[0] if data_set.xerr_rows is not None else -1
            _yerr_rows_count = data_set.yerr_rows[1] + 1 - data_set.yerr_rows[0] if data_set.xerr_rows is not None else -1

            if _x_rows_count != _y_rows_count:
                print(f"The number of data points for x_rows and y_rows do not match in graph {graph_number + 1}, data_set {data_set_number + 1}.")
                print(f"x_rows: {_x_rows_count}, y_rows: {_y_rows_count}")
                _data_check_passed = False

            if _xerr_rows_count != -1 and _xerr_rows_count != _x_rows_count:
                print(f"The number of error values for xerr_rows and x_rows do not match in graph {graph_number + 1}, data_set {data_set_number + 1}.")
                print(f"xerr_rows: {_xerr_rows_count}, x_rows: {_x_rows_count}")
                _data_check_passed = False

            if _yerr_rows_count != -1 and _yerr_rows_count != _y_rows_count:
                print(f"The number of data points for yerr_rows and y_rows do not match in graph {graph_number + 1}, data_set {data_set_number + 1}.")
                print(f"yerr_rows: {_yerr_rows_count}, y_rows: {_y_rows_count}")
                _data_check_passed = False

    return _data_check_passed


def __main__():
    """Graph all GraphData

    All GraphData objects are turned into a downloadable graph that
    pops up in a separate window. Closing one graph opens the next
    graph.

    :return: void
    """

    # Run data validation checks
    _data_check_passed = data_validation_checks()
    if not _data_check_passed:
        print("Data validation failed. Exiting script.")
        sys.exit(0)

    workbook = pyxl.load_workbook(input_file_path, data_only=True)
    worksheet = workbook.active

    for graph in graphs:
        read_graph_axes(worksheet, graph)
        create_graph(graph)

__main__()
