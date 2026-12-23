import openmc


def create_cylindrical_pin(fuel_radius, clad_inner_radius, clad_outer_radius, pitch, fuel_material, gap_material, clad_material, moderator_material) -> openmc.Universe:
    """Create a cylindrical pin geometry with fuel, cladding, and moderator.

    Parameters
    ----------
    fuel_radius : float
        The radius of the fuel region in centimeters.
    clad_inner_radius : float
        The inner radius of the cladding region in centimeters.
    clad_outer_radius : float
        The outer radius of the cladding region in centimeters.
    pitch : float
        The pitch of the pin lattice in centimeters.
    fuel_material : openmc.Material
        The material for the fuel region.
    gap_material : openmc.Material
        The material for the gap region.
    clad_material : openmc.Material
        The material for the cladding region.
    moderator_material : openmc.Material
        The material for the moderator region.

    Returns
    -------
    openmc.Universe
        The universe object representing the cylindrical pin.
    """
    # Create surfaces for fuel, cladding, and moderator
    fuel_surface = openmc.ZCylinder(r=fuel_radius)
    clad_inner_surface = openmc.ZCylinder(r=clad_inner_radius)
    clad_outer_surface = openmc.ZCylinder(r=clad_outer_radius)

    # Create cells for each region
    fuel_cell = openmc.Cell(name='Fuel Cell', fill=fuel_material, region=-fuel_surface)
    gap_cell = openmc.Cell(name='Gap Cell', fill=gap_material, region=+fuel_surface & -clad_inner_surface)
    clad_cell = openmc.Cell(name='Cladding Cell', fill=clad_material, region=+clad_inner_surface & -clad_outer_surface)

    # Create a moderator cell that surrounds the cladding and extends to the pitch boundaries
    x_min = openmc.XPlane(x0=-pitch/2, boundary_type='reflective')
    x_max = openmc.XPlane(x0=pitch/2, boundary_type='reflective')
    y_min = openmc.YPlane(y0=-pitch/2, boundary_type='reflective')
    y_max = openmc.YPlane(y0=pitch/2, boundary_type='reflective')
    moderator_region = +clad_outer_surface & +x_min & -x_max & +y_min & -y_max
    moderator_cell = openmc.Cell(name='Moderator Cell', fill=moderator_material, region=moderator_region)

    return openmc.Universe(cells=[fuel_cell, gap_cell, clad_cell, moderator_cell])