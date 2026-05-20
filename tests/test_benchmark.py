import numpy as np

from precip_foundation_forecast.benchmark import score_forecast


def test_score_forecast_has_expected_keys():
    pred = np.array([0.2, 1.5, 2.3, 0.0])
    truth = np.array([0.0, 1.1, 1.8, 0.1])
    base_prob = np.array([0.1, 0.4, 0.6, 0.2])
    scores = score_forecast(pred, base_prob, truth, threshold_mm=1.0, bins=4)
    assert set(["brier_score", "baseline_brier_score", "csi", "ets", "mae_mm", "rmse_mm", "bias", "reliability"]).issubset(scores.keys())
    assert len(scores["reliability"]) == 4
