from __future__ import annotations

import math

import numpy as np


def _binary_event(values: np.ndarray, threshold: float) -> np.ndarray:
    return (values >= threshold).astype(int)


def brier_score(prob: np.ndarray, obs: np.ndarray) -> float:
    return float(np.mean((prob - obs) ** 2))


def mae(pred: np.ndarray, truth: np.ndarray) -> float:
    return float(np.mean(np.abs(pred - truth)))


def rmse(pred: np.ndarray, truth: np.ndarray) -> float:
    return float(np.sqrt(np.mean((pred - truth) ** 2)))


def bias(pred: np.ndarray, truth: np.ndarray) -> float:
    denom = float(np.mean(truth)) or 1e-6
    return float(np.mean(pred) / denom)


def csi(pred_event: np.ndarray, obs_event: np.ndarray) -> float:
    hits = np.sum((pred_event == 1) & (obs_event == 1))
    misses = np.sum((pred_event == 0) & (obs_event == 1))
    false_alarms = np.sum((pred_event == 1) & (obs_event == 0))
    denom = hits + misses + false_alarms
    return float(hits / denom) if denom else 0.0


def ets(pred_event: np.ndarray, obs_event: np.ndarray) -> float:
    hits = np.sum((pred_event == 1) & (obs_event == 1))
    misses = np.sum((pred_event == 0) & (obs_event == 1))
    false_alarms = np.sum((pred_event == 1) & (obs_event == 0))
    total = hits + misses + false_alarms + np.sum((pred_event == 0) & (obs_event == 0))
    random_hits = ((hits + misses) * (hits + false_alarms)) / total if total else 0.0
    denom = hits + misses + false_alarms - random_hits
    return float((hits - random_hits) / denom) if denom else 0.0


def reliability(prob: np.ndarray, obs: np.ndarray, bins: int = 5) -> list[dict[str, float]]:
    edges = np.linspace(0.0, 1.0, bins + 1)
    rows = []
    for i in range(bins):
        lo, hi = edges[i], edges[i + 1]
        mask = (prob >= lo) & (prob <= hi if i == bins - 1 else prob < hi)
        count = int(np.sum(mask))
        if count == 0:
            rows.append({"bin_start": float(lo), "bin_end": float(hi), "forecast_mean": math.nan, "observed_freq": math.nan, "count": 0})
            continue
        rows.append(
            {
                "bin_start": float(lo),
                "bin_end": float(hi),
                "forecast_mean": float(np.mean(prob[mask])),
                "observed_freq": float(np.mean(obs[mask])),
                "count": count,
            }
        )
    return rows


def score_forecast(pred_mm: np.ndarray, baseline_prob: np.ndarray, truth_mm: np.ndarray, threshold_mm: float, bins: int = 5) -> dict:
    obs_event = _binary_event(truth_mm, threshold_mm)
    pred_prob = np.clip(pred_mm / max(threshold_mm * 3.0, 1.0), 0.0, 1.0)
    pred_event = _binary_event(pred_mm, threshold_mm)
    base_prob = np.clip(baseline_prob, 0.0, 1.0)
    return {
        "brier_score": brier_score(pred_prob, obs_event),
        "baseline_brier_score": brier_score(base_prob, obs_event),
        "csi": csi(pred_event, obs_event),
        "ets": ets(pred_event, obs_event),
        "mae_mm": mae(pred_mm, truth_mm),
        "rmse_mm": rmse(pred_mm, truth_mm),
        "bias": bias(pred_mm, truth_mm),
        "reliability": reliability(pred_prob, obs_event, bins=bins),
    }
