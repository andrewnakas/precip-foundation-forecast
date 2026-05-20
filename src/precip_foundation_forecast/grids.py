from dataclasses import asdict, dataclass

import numpy as np


@dataclass(frozen=True)
class GridPoint:
    x: int
    y: int
    lat: float
    lon: float


@dataclass(frozen=True)
class ForecastCube:
    lead_hours: list[int]
    values_mm: list[list[float]]


def build_grid(nx: int, ny: int, origin_lat: float, origin_lon: float, dx_km: float) -> list[GridPoint]:
    dlat = dx_km / 111.0
    dlon = dx_km / (111.0 * max(np.cos(np.radians(origin_lat)), 0.2))
    points: list[GridPoint] = []
    for y in range(ny):
        for x in range(nx):
            points.append(
                GridPoint(
                    x=x,
                    y=y,
                    lat=origin_lat + y * dlat,
                    lon=origin_lon + x * dlon,
                )
            )
    return points


def serialize_grid(points: list[GridPoint]) -> list[dict[str, float | int]]:
    return [asdict(point) for point in points]
