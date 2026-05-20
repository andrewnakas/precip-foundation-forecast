# Precip Foundation Forecast

A benchmark-first starter app for **3 km precipitation forecasting** built around **zero-shot / pretrained weather foundation model adapters**, rich covariates, and a static GitHub Pages dashboard.

## What this is

This repository is a strong prototype for exploring whether a zero-shot precipitation stack can outperform operational baselines on your target region and lead times.

It includes:
- a Python forecasting core
- a rich covariate catalog
- pluggable zero-shot model adapters
- a deterministic demo forecaster that runs without giant checkpoints
- a benchmark harness against baseline products
- a React dashboard deployable to GitHub Pages
- CI and Pages workflows

## What this is not

This repo does **not** guarantee beating NWS or NBM out of the box. That would require:
- region-specific benchmark design
- quality-controlled truth data
- strict train/validation/test time splits
- operational latency accounting
- careful thresholding and calibration
- evaluation across multiple weather regimes

The repo is designed to make that comparison credible.

## Architecture

```text
src/precip_foundation_forecast/
  cli.py              # demo artifact generator
  config.py           # app and benchmark config
  covariates.py       # rich predictor catalog
  grids.py            # 3 km grid + forecast cube helpers
  models.py           # zero-shot model adapter interface + demo ensemble
  benchmark.py        # verification metrics
  demo.py             # deterministic sample forecast generation
web/
  src/                # Pages dashboard
  public/demo/        # demo forecast + benchmark artifacts
scripts/
  generate_demo.py    # refresh demo data for backend + frontend
.github/workflows/
  ci.yml              # test + build
  pages.yml           # deploy dashboard to GitHub Pages
```

## Covariate strategy

The included catalog favors broad meteorological signal coverage:
- **NWP**: HRRR, RAP, GFS, NBM
- **Satellite**: GOES cloud-top temperature, water vapor, IR texture
- **Hydromet**: IMERG/GPM precipitation, radar composites, lightning density
- **Thermodynamics**: CAPE, CIN, PWAT, lifted index, lapse rates
- **Kinematics**: wind components, shear, storm-relative helicity, divergence
- **Surface / land**: DEM, slope, land cover, NDVI proxy slots, soil moisture
- **Context**: local climatology, seasonal harmonics, time of day, lagged precip, neighborhood stats

## Quickstart

### Backend

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e . pytest
python scripts/generate_demo.py
pytest
```

### Frontend

```bash
cd web
npm install
npm run build
```

### CLI

```bash
precip-foundation-forecast --output-dir data/demo
```

## Benchmark methodology

The benchmark module computes:
- Brier score
- CSI / critical success index
- ETS / equitable threat score
- MAE
- RMSE
- bias
- reliability bins

The sample benchmark compares:
- `heuristic-ensemble-zeroshot`
- `nbm-baseline`
- `persistence-baseline`

Swap in real adapters for GraphCast, Aurora, FourCastNet, or other checkpoint-backed models once your runtime and licenses are set.

## GitHub Pages

The web app is statically exported with a repo-aware base path so it can deploy to:
`https://<user>.github.io/precip-foundation-forecast/`

## Suggested next upgrades

1. Wire real HRRR/NBM/IMERG ingestion
2. Add checkpoint-backed GraphCast/Aurora/FourCastNet adapters
3. Introduce spatial verification (Fractions Skill Score, SAL)
4. Add calibration / isotonic mapping per lead time
5. Add regional benchmark packs and truth ingestion

