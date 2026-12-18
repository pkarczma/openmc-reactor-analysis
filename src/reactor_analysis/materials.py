import openmc


def create_uo2_fuel(enrichment, temperature=900) -> openmc.Material:
    """Create uranium dioxide fuel with the specified enrichment and temperature.

    Parameters
    ----------
    enrichment : float
        The enrichment of U-235 in the fuel (in weight percent).
    temperature : float, optional
        The temperature of the material in Kelvin. If None, the default temperature is used.
    
    Returns
    -------
    openmc.Material
        The uranium dioxide fuel material.
    """
    uo2 = openmc.Material(name='UO2 Fuel')
    uo2.set_density('g/cm3', 10.4)  # Typical density of UO2 fuel
    uo2.add_element('U', 1.0, enrichment=enrichment)
    uo2.add_element('O', 2.0)
    if temperature is not None:
        uo2.temperature = temperature
    return uo2


def create_zircaloy_cladding(temperature=600) -> openmc.Material:
    """Create zirconium alloy cladding with the specified temperature.

    Parameters
    ----------
    temperature : float, optional
        The temperature of the material in Kelvin. If None, the default temperature is used.
    
    Returns
    -------
    openmc.Material
        The zirconium alloy cladding material.
    """
    zircaloy = openmc.Material(name='Zircaloy Cladding')
    zircaloy.set_density('g/cm3', 6.55)  # Typical density of Zircaloy
    zircaloy.add_element('Zr', 1.0)
    if temperature is not None:
        zircaloy.temperature = temperature
    return zircaloy


def create_water_moderator(temperature=300, boron_ppm=0.0) -> openmc.Material:
    """Create light water moderator with the specified temperature and optional boron concentration.

    Parameters
    ----------
    temperature : float, optional
        The temperature of the material in Kelvin. If None, the default temperature is used.
    boron_ppm : float, optional
        The concentration of boron in parts per million (ppm). Default is 0.0 ppm.

    Returns
    -------
    openmc.Material
        The light water moderator material.
    """
    water = openmc.Material(name='Light Water')
    water.set_density('g/cm3', 0.997)  # Typical density of water at room temperature
    water.add_element('H', 2.0)
    water.add_element('O', 1.0)
    if boron_ppm > 0:
        water.add_element('B', boron_ppm / 1e6)  # Convert ppm to fraction
    if temperature is not None:
        water.temperature = temperature
    water.add_s_alpha_beta('c_H_in_H2O')  # Add thermal scattering data for hydrogen in water
    return water