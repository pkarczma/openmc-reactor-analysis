
import openmc

# Load the geometry exported by your model
geometry = openmc.Geometry.from_xml("geometry.xml")

plot = openmc.Plot()
plot.filename = "pin_cell_geometry"
plot.basis = "xy"
plot.origin = (0.0, 0.0, 0.0)
plot.width = (1.5, 1.5)
plot.pixels = (800, 800)
plot.color_by = "material"

# Export the plot definition
plots = openmc.Plots([plot])
plots.export_to_xml()

# Generate the image
openmc.plot_geometry()