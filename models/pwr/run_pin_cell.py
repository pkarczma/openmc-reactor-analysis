from pin_cell import model

# Run the OpenMC simulation
statepoint_file = model.run()

print(f"Simulation completed. Statepoint file: {statepoint_file}")
