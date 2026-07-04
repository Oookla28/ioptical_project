from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional
import json

from fastapi import FastAPI
from pydantic import BaseModel, Field

import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from guangmai_ml.config import PROJECT_ROOT
from guangmai_ml.inference import GuangmaiPredictor
from guangmai_ml.edge_runtime import EdgeRuntime

app = FastAPI(title="光脉智联机器学习推理服务", version="1.0.0")
predictor: Optional[GuangmaiPredictor] = None
edge_runtime: Optional[EdgeRuntime] = None


class PredictRequest(BaseModel):
    device_id: str = "DAS-GM-001"
    edge_id: str = "EDGE-GM-01"
    facility_type: str = "gas_pipeline"
    channel_id: str = "CH-01"
    source_type: str = "manual_verified"
    distance_km: float = 12.43
    window_seconds: int = 5
    temperature_mean: float = 27.2
    temperature_max: float = 28.5
    temperature_slope: float = 0.05
    strain_mean: float = 0.13
    strain_delta: float = 0.06
    strain_trend: float = 0.02
    vibration_peak: float = 42.0
    vibration_rms: float = 25.0
    vibration_energy: float = 90.0
    vibration_impulse_count: int = 2
    acoustic_mean: float = 30.0
    acoustic_peak: float = 48.0
    acoustic_energy: float = 85.0
    acoustic_persistence: float = 0.20
    dominant_frequency: float = 165.0
    spatial_gradient: float = 0.18
    spatial_width: float = 17.0
    local_noise_baseline: float = 0.35
    facility_weight: float = 1.18
    key_area_weight: float = 1.12
    device_confidence: float = 0.94


@app.on_event("startup")
def _startup() -> None:
    global predictor, edge_runtime
    predictor = GuangmaiPredictor()
    edge_runtime = EdgeRuntime(edge_id="EDGE-GM-01", online=True)


@app.get("/health")
def health() -> Dict[str, Any]:
    return {"status": "ok", "service": "guangmai-ml", "mode": "cloud-edge"}


@app.get("/model/status")
def model_status() -> Dict[str, Any]:
    meta_path = PROJECT_ROOT / "models/model_metadata.json"
    if not meta_path.exists():
        return {"ready": False, "message": "model_metadata.json not found"}
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    return {
        "ready": True,
        "project": meta.get("project"),
        "classes": meta.get("classes"),
        "classification": meta.get("classification"),
        "risk_regression": meta.get("risk_regression"),
        "calibration": meta.get("calibration"),
    }


@app.post("/predict")
def predict(req: PredictRequest) -> Dict[str, Any]:
    assert predictor is not None
    return predictor.predict_one(req.dict())


@app.post("/edge/infer")
def edge_infer(req: PredictRequest) -> Dict[str, Any]:
    assert edge_runtime is not None
    return edge_runtime.infer(req.dict())


@app.post("/edge/sync")
def edge_sync() -> Dict[str, Any]:
    assert edge_runtime is not None
    return edge_runtime.sync_cache()


@app.get("/demo/snapshot")
def demo_snapshot() -> Dict[str, Any]:
    paths = [
        PROJECT_ROOT / "data/demo_payloads/data_snapshot.json",
        PROJECT_ROOT / "reports/metrics.json",
    ]
    out: Dict[str, Any] = {}
    for p in paths:
        if p.exists():
            out[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    return out
