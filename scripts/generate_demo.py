from pathlib import Path
import json

from precip_foundation_forecast.demo import generate_demo_payload, write_demo_artifacts

ROOT = Path(__file__).resolve().parents[1]

payload = write_demo_artifacts(ROOT / "data" / "demo")
(ROOT / "web" / "public" / "demo").mkdir(parents=True, exist_ok=True)
(ROOT / "web" / "public" / "demo" / "forecast_demo.json").write_text(json.dumps(payload, indent=2))
print("Wrote demo artifacts")
