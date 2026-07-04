from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple
import json

import joblib
import numpy as np
import pandas as pd

from .config import PROJECT_ROOT
from .features import alert_level, chinese_label, chinese_level, input_columns, make_single_sample, validate_feature_frame


class GuangmaiPredictor:
    """Load trained models and run event classification + risk scoring."""

    def __init__(self, model_dir: Path | None = None) -> None:
        self.model_dir = model_dir or (PROJECT_ROOT / "models")
        self.classifier = joblib.load(self.model_dir / "event_classifier.joblib")
        self.regressor = joblib.load(self.model_dir / "risk_regressor.joblib")
        with (self.model_dir / "model_metadata.json").open("r", encoding="utf-8") as f:
            self.metadata = json.load(f)
        self.classes = list(self.metadata.get("classes", []))

    def predict_frame(self, df: pd.DataFrame) -> List[Dict[str, object]]:
        X = validate_feature_frame(df)[input_columns()]
        labels = self.classifier.predict(X)
        probs = self.classifier.predict_proba(X)
        risk = self.regressor.predict(X)
        outputs: List[Dict[str, object]] = []
        for idx, label in enumerate(labels):
            risk_score = float(max(0, min(100, risk[idx])))
            level = alert_level(risk_score)
            prob_map = {str(cls): float(probs[idx][j]) for j, cls in enumerate(self.classes)}
            top_probs = sorted(prob_map.items(), key=lambda kv: kv[1], reverse=True)[:3]
            outputs.append({
                "event_label": str(label),
                "event_name": chinese_label(str(label)),
                "risk_score": round(risk_score, 2),
                "risk_level": level,
                "risk_level_name": chinese_level(level),
                "confidence": round(float(max(prob_map.values())) * 100, 2),
                "class_probabilities": {k: round(v, 4) for k, v in prob_map.items()},
                "top_classes": [{"label": k, "name": chinese_label(k), "probability": round(v, 4)} for k, v in top_probs],
                "feature_contributions": self._simple_contributions(X.iloc[idx].to_dict()),
            })
        return outputs

    def predict_one(self, payload: Dict[str, object]) -> Dict[str, object]:
        df = make_single_sample(payload)
        out = self.predict_frame(df)[0]
        out["device_id"] = str(payload.get("device_id", "DAS-GM-001"))
        out["edge_id"] = str(payload.get("edge_id", "EDGE-GM-01"))
        out["distance_km"] = float(payload.get("distance_km", 0.0))
        return out

    @staticmethod
    def _simple_contributions(row: Dict[str, object]) -> List[Dict[str, object]]:
        candidates = [
            ("振动短时能量", float(row.get("vibration_energy", 0)) / 500.0),
            ("声学持续性", float(row.get("acoustic_persistence", 0))),
            ("应变趋势", float(row.get("strain_trend", 0)) * 4.0),
            ("温升速率", float(row.get("temperature_slope", 0)) * 1.2),
            ("空间集中度", float(row.get("spatial_gradient", 0))),
            ("设备可信度修正", max(0.0, 1.0 - float(row.get("device_confidence", 1.0))) * 1.4),
        ]
        values = [(name, max(0.0, value)) for name, value in candidates]
        s = sum(v for _, v in values) or 1.0
        return [{"feature": name, "contribution": round(v / s, 4)} for name, v in sorted(values, key=lambda kv: kv[1], reverse=True)]
