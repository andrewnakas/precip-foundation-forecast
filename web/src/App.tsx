import { useEffect, useMemo, useState } from 'react'

type Payload = {
  grid: { nx: number; ny: number; dx_km: number; points: Array<{ x: number; y: number }> }
  covariates: Array<{ name: string; family: string; source: string }>
  models: Array<{ name: string; ready: boolean; notes: string }>
  forecast: { lead_hours: number[]; grid_precip_mm: number[][] }
  benchmark: Array<{ lead_hour: number; brier_score: number; csi: number; ets: number; rmse_mm: number }>
  dashboard_metrics: { best_lead_hour_by_brier: number; mean_rmse_mm: number; mean_csi: number }
  limitations: string[]
}

function heatColor(value: number, max: number) {
  const ratio = Math.max(0, Math.min(1, value / Math.max(max, 0.1)))
  const hue = 220 - ratio * 180
  return `hsl(${hue}, 85%, ${35 + ratio * 25}%)`
}

export default function App() {
  const [data, setData] = useState<Payload | null>(null)
  const [leadIndex, setLeadIndex] = useState(0)

  useEffect(() => {
    fetch('./demo/forecast_demo.json')
      .then((res) => res.json())
      .then(setData)
  }, [])

  const currentGrid = useMemo(() => data?.forecast.grid_precip_mm[leadIndex] ?? [], [data, leadIndex])
  const maxValue = useMemo(() => Math.max(...currentGrid, 1), [currentGrid])

  if (!data) return <main className="shell"><p>Loading dashboard…</p></main>

  return (
    <main className="shell">
      <section className="hero card">
        <div>
          <p className="eyebrow">3 km precipitation forecast workbench</p>
          <h1>Precip Foundation Forecast</h1>
          <p>
            Benchmark-first prototype for rich-covariate, zero-shot weather model evaluation against NWS-style baselines.
          </p>
        </div>
        <div className="stats">
          <div><strong>{data.dashboard_metrics.best_lead_hour_by_brier}h</strong><span>best Brier lead</span></div>
          <div><strong>{data.dashboard_metrics.mean_rmse_mm.toFixed(2)} mm</strong><span>mean RMSE</span></div>
          <div><strong>{data.dashboard_metrics.mean_csi.toFixed(2)}</strong><span>mean CSI</span></div>
        </div>
      </section>

      <section className="grid-two">
        <div className="card">
          <div className="row spread middle">
            <h2>Grid precipitation preview</h2>
            <select value={leadIndex} onChange={(e) => setLeadIndex(Number(e.target.value))}>
              {data.forecast.lead_hours.map((lead, idx) => <option key={lead} value={idx}>+{lead}h</option>)}
            </select>
          </div>
          <div className="gridmap" style={{ gridTemplateColumns: `repeat(${data.grid.nx}, 1fr)` }}>
            {currentGrid.map((value, idx) => (
              <div key={idx} className="cell" style={{ background: heatColor(value, maxValue) }} title={`${value.toFixed(2)} mm`}>
                {value.toFixed(1)}
              </div>
            ))}
          </div>
          <p className="subtle">Synthetic sample artifact for static demo mode. Real deployment should replace this with verified truth and live model outputs.</p>
        </div>

        <div className="card">
          <h2>Benchmark snapshot</h2>
          <div className="benchmark-list">
            {data.benchmark.map((row) => (
              <div key={row.lead_hour} className="benchmark-row">
                <strong>+{row.lead_hour}h</strong>
                <span>Brier {row.brier_score.toFixed(3)}</span>
                <span>CSI {row.csi.toFixed(3)}</span>
                <span>ETS {row.ets.toFixed(3)}</span>
                <span>RMSE {row.rmse_mm.toFixed(2)} mm</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="grid-two">
        <div className="card">
          <h2>Covariate stack</h2>
          <div className="tag-list">
            {data.covariates.map((cov) => (
              <span key={cov.name} className="tag">{cov.source}: {cov.name}</span>
            ))}
          </div>
        </div>

        <div className="card">
          <h2>Model lineup</h2>
          <div className="model-list">
            {data.models.map((model) => (
              <div key={model.name} className="model-row">
                <div>
                  <strong>{model.name}</strong>
                  <p>{model.notes}</p>
                </div>
                <span className={model.ready ? 'ready' : 'pending'}>{model.ready ? 'demo-ready' : 'adapter stub'}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="card">
        <h2>Limitations</h2>
        <ul>
          {data.limitations.map((item) => <li key={item}>{item}</li>)}
        </ul>
      </section>
    </main>
  )
}
