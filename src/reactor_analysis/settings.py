import openmc


def create_eigenvalue_settings(particles=10000, batches=100, inactive=20, source_box=None) -> openmc.Settings:
    """Create OpenMC settings for an eigenvalue calculation.

    Parameters
    ----------
    particles : int, optional
        The number of particles per batch. Default is 10000.
    batches : int, optional
        The total number of batches to simulate. Default is 100.
    inactive : int, optional
        The number of inactive batches to discard before collecting results. Default is 10.
    source_box : list of float, optional
        The bounding box for the initial source distribution, specified as [x_min, x_max, y_min, y_max, z_min, z_max]. If None, the default source distribution is used.

    Returns
    -------
    openmc.Settings
        The settings object configured for an eigenvalue calculation.
    """
    settings = openmc.Settings()
    settings.run_mode = 'eigenvalue'
    settings.particles = particles
    settings.batches = batches
    settings.inactive = inactive
    settings.temperature = {'method': 'interpolation'}
    # Initial neutron source distribution
    if source_box is None:
        source_box = openmc.stats.Box([-0.5, -0.5, -0.5], [0.5, 0.5, 0.5])
    settings.source = openmc.IndependentSource(space=source_box)
    return settings