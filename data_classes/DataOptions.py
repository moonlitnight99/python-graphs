from dataclasses import dataclass

@dataclass
class DataOptions:

    """
    This class contains advanced display options for the plotted data.
    Default values are provided for all options.

    data_format: str
        : Default value: 'o'
        : This is the shape of each data point marker.
          Marker Reference: https://www.w3schools.com/python/matplotlib_markers.asp
    data_color: str
        : Default value: 'blue'
        : This is the color of each data point for this data set.
          Color Reference: https://www.w3schools.com/python/matplotlib_markers.asp
    data_alpha: float
        : Default value: 1.0
        : This is the opacity of each data point, from 0 (transparent) to 1.0 (solid).
    data_error_color: str
        : Default value: 'grey'
        : This is the color of each data error bar for this data set, assuming the error is provided.
          Color Reference: https://www.w3schools.com/python/matplotlib_markers.asp
    data_error_capsize: int
        : Default value: 5
        : This is the size of the end cap in pixels for the data error bar, assuming the error is provided.
    line_color: str
        : Default value: 'red'
        : This is the color of the line of best fit, assuming a line of best fit is created.
          Color Reference (for markers, but it still works): https://www.w3schools.com/python/matplotlib_markers.asp
    line_degree: int
        : Default value: 1
        : This is the degree of the line of best fit, assuming a line of best fit is created.
          Degree 1 = linear, Degree 2 = exponential, etc.
    """

    data_format: str
    data_color: str
    data_alpha: float
    data_error_color: str
    data_error_capsize: int
    line_color: str
    # 1 is a linear fit, 2 is a polynomial fit, etc.
    line_degree: int

    def __init__(
            self,
            data_format: str = 'o',
            data_color: str = 'blue',
            data_alpha: float = 1.0,
            data_error_color: str = 'grey',
            data_error_capsize: int = 5,
            line_color: str = 'red',
            line_degree: int = 1
    ):
        self.data_format = data_format
        self.data_color = data_color
        self.data_alpha = data_alpha
        self.data_error_color = data_error_color
        self.data_error_capsize = data_error_capsize
        self.line_color = line_color
        self.line_degree = line_degree
