from dataclasses import dataclass

from data_classes.DataOptions import DataOptions
from data_classes.PlotPointSet import PlotPointSet


@dataclass
class LineOfBestFit(PlotPointSet):

    """
    This class extends the :class:`data_classes.PlotPointSet.PlotPointSet` and creates a line of best fit for the
    plotted data. All data values for a PlotPointSet can also be set in this class.

    line_label: str
        : Default value: empty string
        : The label of the line of best fit that will be displayed on the graph.
    PlotPointSet values
        : Please see :class:`data_classes.PlotPointSet.PlotPointSet` for more information.
    """

    line_label: str

    def __init__(
            self,
            x_column: int,
            x_rows: tuple[int,int],
            y_column: int,
            y_rows: tuple[int,int],
            line_label: str = "",
            xerr_column: int = -1,
            xerr_rows: tuple[int,int] = None,
            yerr_column: int = -1,
            yerr_rows: tuple[int,int] = None,
            data_options: DataOptions = DataOptions()
    ):
        self.line_label = line_label
        super().__init__(
            x_column,
            x_rows,
            y_column,
            y_rows,
            xerr_column,
            xerr_rows,
            yerr_column,
            yerr_rows,
            data_options,
        )
