from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ModelDescriptor:
    name: str
    family: str
    ready: bool
    notes: str


class BaseFoundationAdapter:
    descriptor: ModelDescriptor

    def predict(self, feature_stack: np.ndarray, lead_hours: list[int]) -> np.ndarray:
        raise NotImplementedError


class PlaceholderAdapter(BaseFoundationAdapter):
    def __init__(self, name: str, notes: str):
        self.descriptor = ModelDescriptor(name=name, family="foundation", ready=False, notes=notes)

    def predict(self, feature_stack: np.ndarray, lead_hours: list[int]) -> np.ndarray:
        raise RuntimeError(f"{self.descriptor.name} adapter is a placeholder and needs checkpoint/runtime wiring")


class HeuristicEnsembleAdapter(BaseFoundationAdapter):
    def __init__(self):
        self.descriptor = ModelDescriptor(
            name="heuristic-ensemble-zeroshot",
            family="demo",
            ready=True,
            notes="Deterministic weighted blend of convective, moisture, persistence, and baseline signals",
        )

    def predict(self, feature_stack: np.ndarray, lead_hours: list[int]) -> np.ndarray:
        base = feature_stack[:, 0]
        conv = feature_stack[:, 1]
        moisture = feature_stack[:, 2]
        persistence = feature_stack[:, 3]
        terrain = feature_stack[:, 4]
        preds = []
        for lead in lead_hours:
            decay = np.exp(-lead / 18.0)
            pulse = 0.55 * base + 0.20 * conv + 0.15 * moisture + 0.08 * persistence + 0.02 * terrain
            preds.append(np.clip(pulse * decay * (1.0 + 0.08 * np.sin(lead / 3.0)), 0.0, None))
        return np.vstack(preds)


def default_model_lineup() -> list[ModelDescriptor]:
    return [
        HeuristicEnsembleAdapter().descriptor,
        PlaceholderAdapter("graphcast-zeroshot", "Wire to licensed/pretrained GraphCast runtime").descriptor,
        PlaceholderAdapter("aurora-zeroshot", "Wire to pretrained Aurora checkpoint/runtime").descriptor,
        PlaceholderAdapter("fourcastnet-zeroshot", "Wire to pretrained FourCastNet runtime").descriptor,
    ]
