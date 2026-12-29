import openmc
from matplotlib import axes
import matplotlib.pyplot as plt


def plot_geometry(model: openmc.Model, width: tuple, basis: str = 'xy', origin: tuple = (0, 0, 0), pixels: tuple = (1000, 1000)) -> axes.Axes:
    """Plot a two-dimensional cross-section of the OpenMC model.

    Parameters
    ----------
    model : openmc.Model
        The OpenMC model to visualise.
    width : tuple of float
        The size of the plot in centimeters (width, height).
    basis : str
        The basis for the plot ('xy', 'xz', or 'yz').
    origin : tuple of float
        The coordinates of the centre of the plot in centimeters (x, y, z).
    pixels : tuple of int
        Resolution of the generated image (width, height).

    Returns
    -------
    axes : matplotlib.axes.Axes
        The axes object containing the plot.
    """
    cell_colours = {
        "Fuel Cell": "gold",
        "Gap Cell": "white",
        "Cladding Cell": "grey",
        "Moderator Cell": "skyblue"
    }

    colors = {}

    for cell in model.geometry.get_all_cells().values():
        if cell.name in cell_colours:
            colors[cell] = cell_colours[cell.name]

    axes = model.plot(origin=origin, width=width, pixels=pixels, basis=basis, color_by='cell', legend=True, colors=colors)

    return axes