import openmc

statepoint = openmc.StatePoint("statepoint.100.h5")

print(f"Run mode: {statepoint.run_mode}")
print(f"Batches: {statepoint.n_batches}")
print(f"Inactive batches: {statepoint.n_inactive}")
print(f"Particles per generation: {statepoint.n_particles}")

print("\nResults:")
print(f"k-effective: {statepoint.keff}")

print("\nGlobal tallies:")
for tally in statepoint.global_tallies:
    print(
        tally["name"].decode(),
        f"{tally['mean']:.6f}",
        f"+/- {tally['std_dev']:.6f}"
    )