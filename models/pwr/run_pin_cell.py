import matplotlib.pyplot as plt

from pin_cell import model, PIN_PITCH
from reactor_analysis.visualisation import plot_geometry

# --------------------------------------------
# Geometry Visualization
# --------------------------------------------

plot_geometry(model=model, width=(PIN_PITCH, PIN_PITCH), basis='xy')

plt.show()

# --------------------------------------------
# Neutron Transport Simulation
# --------------------------------------------

statepoint_file = model.run()

print(f"Simulation completed. Statepoint file: {statepoint_file}")
