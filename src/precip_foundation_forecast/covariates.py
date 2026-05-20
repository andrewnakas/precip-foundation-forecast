from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Covariate:
    name: str
    family: str
    source: str
    description: str


COVARIATES = [
    Covariate("hrrr_qpf", "nwp", "HRRR", "High-resolution accumulated precipitation forecast"),
    Covariate("hrrr_reflectivity_max", "nwp", "HRRR", "Simulated composite reflectivity"),
    Covariate("gfs_qpf", "nwp", "GFS", "Global precipitation forecast"),
    Covariate("nbm_pop", "nwp", "NBM", "Probability of precipitation baseline"),
    Covariate("imerg_precip_rate", "hydromet", "GPM IMERG", "Satellite-estimated recent precipitation"),
    Covariate("goes_ctt", "satellite", "GOES", "Cloud-top temperature"),
    Covariate("goes_wv", "satellite", "GOES", "Water vapor brightness signal"),
    Covariate("radar_mosaic_dbz", "radar", "MRMS", "Radar composite reflectivity"),
    Covariate("lightning_density", "electrical", "GLM", "Recent lightning flash density"),
    Covariate("cape", "thermo", "HRRR/GFS", "Convective available potential energy"),
    Covariate("cin", "thermo", "HRRR/GFS", "Convective inhibition"),
    Covariate("pwat", "thermo", "HRRR/GFS", "Precipitable water"),
    Covariate("u10", "kinematic", "HRRR/GFS", "10m u-wind"),
    Covariate("v10", "kinematic", "HRRR/GFS", "10m v-wind"),
    Covariate("bulk_shear_0_6km", "kinematic", "HRRR/GFS", "0-6 km bulk shear"),
    Covariate("soil_moisture_top", "land", "SMAP/land-surface", "Near-surface soil moisture"),
    Covariate("elevation", "terrain", "DEM", "Terrain elevation"),
    Covariate("terrain_slope", "terrain", "DEM", "Terrain slope"),
    Covariate("land_cover_class", "land", "NLCD/ESA", "Dominant land cover category"),
    Covariate("climo_precip_percentile", "context", "ERA5/climatology", "Climatological wetness percentile"),
    Covariate("lag1h_precip", "context", "derived", "Observed precip lagged by 1 hour"),
    Covariate("lag3h_precip", "context", "derived", "Observed precip lagged by 3 hours"),
    Covariate("neighborhood_mean_15km", "context", "derived", "15 km neighborhood precip mean"),
    Covariate("hour_sin", "time", "derived", "Local solar time harmonic"),
    Covariate("doy_cos", "time", "derived", "Seasonal harmonic"),
]


def covariate_catalog() -> list[dict[str, str]]:
    return [asdict(item) for item in COVARIATES]
