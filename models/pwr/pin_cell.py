import openmc

from reactor_analysis.materials import create_uo2_fuel, create_zircaloy_cladding, create_water_moderator
from reactor_analysis.geometry import create_cylindrical_pin

FUEL_RADIUS = 0.4095  # cm
GAP_RADIUS = 0.4180   # cm
CLAD_RADIUS = 0.475   # cm
PIN_PITCH = 1.2600    # cm

FUEL_ENRICHMENT = 4.0  # weight percent U-235

fuel = create_uo2_fuel(enrichment=FUEL_ENRICHMENT, temperature=900)
clad = create_zircaloy_cladding(temperature=600)
water = create_water_moderator(temperature=580)

gap_material = None # placeholder for gap material, typically a void or helium

pin_universe = create_cylindrical_pin(
    fuel_radius=FUEL_RADIUS,
    clad_inner_radius=GAP_RADIUS,
    clad_outer_radius=CLAD_RADIUS,
    pitch=PIN_PITCH,
    fuel_material=fuel,
    gap_material=gap_material,
    clad_material=clad,
    moderator_material=water
)

geometry = openmc.Geometry(pin_universe)

geometry.export_to_xml('geometry.xml')

# Assemble the model
model = openmc.Model(geometry=geometry)