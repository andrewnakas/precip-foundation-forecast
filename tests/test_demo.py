from precip_foundation_forecast.demo import generate_demo_payload


def test_generate_demo_payload_shape():
    payload = generate_demo_payload()
    grid = payload["grid"]
    forecast = payload["forecast"]
    assert len(grid["points"]) == grid["nx"] * grid["ny"]
    assert len(forecast["grid_precip_mm"]) == len(forecast["lead_hours"])
    assert len(payload["benchmark"]) == len(forecast["lead_hours"])
