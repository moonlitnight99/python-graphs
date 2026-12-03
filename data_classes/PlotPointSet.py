from dataclasses import dataclass

from data_classes.DataOptions import DataOptions


@dataclass
class PlotPointSet:

    """
    This class plots a set of data on a graph. The values in the class determine the limits of the set from the
    data inputs.

    x_column: int
        : The column from an Excel spreadsheet that will be plotted on the x-axis.
          The column number starts at 1: Column A = 1, Column B = 2, etc.
    x_rows: tuple[int,int]
        : The initial and final rows that will be plotted on the x-axis, inclusive.
          The row numbers are the same as the rows in the Excel spreadsheet.
          The number of rows for the x-axis must be the same as the number of rows for the y-axis.
    x_axis: list[float]
        : This is calculated by the script and does not need to be edited manually.
    xerr_column: int
        : Optional value paired with xerr_rows
        : The column from an Excel spreadsheet that corresponds to the error plotted on the x-axis for each data point.
          The column number starts at 1: Column A = 1, Column B = 2, etc.
    xerr_rows: tuple[int,int]
        : Optional value paired with xerr_columns
        : The initial and final rows that corresponds to the error plotted on the x-axis, inclusive.
          The row numbers are the same as the rows in the Excel spreadsheet.
          The number of rows must be the same as the number of rows for the x-axis.
    xerr_axis: list[float]
        : This is calculated by the script and does not need to be edited manually.
    y_column: int
        : The column from an Excel spreadsheet that will be plotted on the y-axis.
          The column number starts at 1: Column A = 1, Column B = 2, etc.
    y_rows: tuple[int,int]
        : The initial and final rows that will be plotted on the y-axis, inclusive.
          The row numbers are the same as the rows in the Excel spreadsheet.
          The number of rows for the y-axis must be the same as the number of rows for the x-axis.
    y_axis: list[float]
        : This is calculated by the script and does not need to be edited manually.
    yerr_column: int
        : Optional value paired with yerr_rows
        : The column from an Excel spreadsheet that corresponds to the error plotted on the y-axis for each data point.
          The column number starts at 1: Column A = 1, Column B = 2, etc.
    yerr_rows: tuple[int,int]
        : Optional value paired with yerr_columns
        : The initial and final rows that corresponds to the error plotted on the y-axis, inclusive.
          The row numbers are the same as the rows in the Excel spreadsheet.
          The number of rows must be the same as the number of rows for the y-axis.
    yerr_axis: list[float]
        : This is calculated by the script and does not need to be edited manually.
    data_options: DataOptions
        : Advanced display options for the plotted data. Default values are provided.
          Please see :class:`data_classes.DataOptions.DataOptions` for more information.
    """

    x_column: int
    x_rows: tuple[int,int]
    x_axis: list[float]
    xerr_column: int
    xerr_rows: tuple[int,int]
    xerr_axis: list[float]
    y_column: int
    y_rows: tuple[int,int]
    y_axis: list[float]
    yerr_column: int
    yerr_rows: tuple[int,int]
    yerr_axis: list[float]
    data_options: DataOptions

    def __init__(
            self,
            x_column: int,
            x_rows: tuple[int,int],
            y_column: int,
            y_rows: tuple[int,int],
            xerr_column: int = -1,
            xerr_rows: tuple[int,int] = None,
            yerr_column: int = -1,
            yerr_rows: tuple[int,int] = None,
            data_options: DataOptions = DataOptions()
    ):
        self.x_column = x_column
        self.x_rows = x_rows
        self.y_column = y_column
        self.y_rows = y_rows
        self.xerr_column = xerr_column
        self.xerr_rows = xerr_rows
        self.yerr_column = yerr_column
        self.yerr_rows = yerr_rows
        self.data_options = data_options
