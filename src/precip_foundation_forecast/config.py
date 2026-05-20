from pydantic import BaseModel, Field


class GridConfig(BaseModel):
    name: str = "demo_front_range"
    nx: int = 12
    ny: int = 8
    dx_km: float = 3.0
    origin_lat: float = 39.4
    origin_lon: float = -105.5


class BenchmarkConfig(BaseModel):
    event_threshold_mm: float = 1.0
    lead_hours: list[int] = Field(default_factory=lambda: [1, 3, 6, 12, 24])
    reliability_bins: int = 5


class AppConfig(BaseModel):
    grid: GridConfig = Field(default_factory=GridConfig)
    benchmark: BenchmarkConfig = Field(default_factory=BenchmarkConfig)
