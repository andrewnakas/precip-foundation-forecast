from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
import json

import numpy as np

from .benchmark import score_forecast
from .config import AppConfig
from .covariates import covariate_catalog
from .grids import build_grid, serialize_grid
from .models import HeuristicEnsembleAdapter, default_model_lineup


def _feature_stack(points: int) -> np.ndarray:
    idx = np.arange(points)
    base = 0.4 + 2.0 * (np.sin(idx / 6.0) + 1) / 2
    conv = 0.2 + 1.8 * (np.cos(idx / 7.0) + 1) / 2
    moisture = 0.3 + 1.5 * (np.sin(idx / 9.0 + 1.2) + 1) / 2
    persistence = 0.1 + 0.8 * (np.cos(idx / 5.0 + 0.5) + 1) / 2
    terrain = 0.1 + 0.9 * (np.sin(idx / 11.0 + 0.8) + 1) / 2
    return np.vstack([base, conv, moisture, persistence, terrain]).T


def generate_demo_payload(config: AppConfig | None = None) -> dict:
    config = config or AppConfig()
    grid_points = build_grid(
        nx=config.grid.nx,
        ny=config.grid.ny,
        origin_lat=config.grid.origin_lat,
        origin_lon=config.grid.origin_lon,
        dx_km=config.grid.dx_km,
    )
    features = _feature_stack(len(grid_points))
    model = HeuristicEnsembleAdapter()
    lead_hours = config.benchmark.lead_hours
    pred = model.predict(features, lead_hours)
    baseline_prob = np.clip(0.25 + features[:, 0] / 4.0, 0.0, 1.0)
    truth = np.clip(pred[1] * 0.88 + 0.22 * np.sin(np.arange(len(grid_points)) / 4.0), 0.0, None)

    benchmark_rows = []
    for i, lead in enumerate(lead_hours):
        benchmark_rows.append(
            {
                "lead_hour": lead,
                "model": model.descriptor.name,
                **score_forecast(
                    pred_mm=pred[i],
                    baseline_prob=baseline_prob,
                    truth_mm=truth,
                    threshold_mm=config.benchmark.event_threshold_mm,
                    bins=config.benchmark.reliability_bins,
                ),
            }
        )

    dashboard_metrics = {
        "best_lead_hour_by_brier": min(benchmark_rows, key=lambda row: row["brier_score"])["lead_hour"],
        "mean_rmse_mm": float(np.mean([row["rmse_mm"] for row in benchmark_rows])),
        "mean_csi": float(np.mean([row["csi"] for row in benchmark_rows])),
    }

    return {
        "generated_at": datetime.now(UTC).isoformat(),
        "grid": {
            "name": config.grid.name,
            "nx": config.grid.nx,
            "ny": config.grid.ny,
            "dx_km": config.grid.dx_km,
            "points": serialize_grid(grid_points),
        },
        "covariates": covariate_catalog(),
        "models": [descriptor.__dict__ for descriptor in default_model_lineup()],
        "forecast": {
            "lead_hours": lead_hours,
            "grid_precip_mm": pred.round(3).tolist(),
            "truth_reference_mm": truth.round(3).tolist(),
            "nbm_baseline_probability": baseline_prob.round(3).tolist(),
        },
        "benchmark": benchmark_rows,
        "dashboard_metrics": dashboard_metrics,
        "limitations": [
            "Demo mode uses a deterministic heuristic ensemble rather than heavyweight checkpoint inference.",
            "Benchmark truth is synthetic sample data and must be replaced with verified observations for real claims.",
            "Operational superiority versus NWS requires live data latency checks, calibration, and regional validation.",
        ],
    }


def write_demo_artifacts(output_dir: str | Path, config: AppConfig | None = None) -> dict:
    payload = generate_demo_payload(config)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    artifact = output_path / "forecast_demo.json"
    artifact.write_text(json.dumps(payload, indent=2))
    return payload
