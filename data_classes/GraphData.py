from dataclasses import dataclass

from data_classes.PlotPointSet import PlotPointSet


@dataclass()
class GraphData:

    """
    This class defines a graph of data that will be produced by the script.

    graph_title: str
        : This is the title of the graph that will be displayed at the top.
    x_title: str
        : This is the title of the x-axis.
    y_title: str
        : This is the title of the y-axis.
    invert_x_axis: bool
        : default value: False
        : This inverts the direction of the x-axis.
    invert_y_axis: bool
        : default value: False
        : This inverts the direction of the y-axis.
    data_sets: list[PlotPointSet]
        : This is the list of plot points or line of best fits to display on the graph.
          Please see :class:`data_classes.PlotPointSet.PlotPointSet` and :class:`data_classes.LineOfBestFit.LineOfBestFit`
          for more information.
    """

    graph_title: str
    x_title: str
    y_title: str
    invert_x_axis: bool
    invert_y_axis: bool
    data_sets: list[PlotPointSet]

    def __init__(
            self,
            graph_title: str,
            x_title: str,
            y_title: str,
            invert_x_axis: bool = False,
            invert_y_axis: bool = False,
            data_sets: list[PlotPointSet] = [],
    ):
        self.graph_title = graph_title
        self.x_title = x_title
        self.y_title = y_title
        self.invert_x_axis = invert_x_axis
        self.invert_y_axis = invert_y_axis
        self.data_sets = data_sets
