from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List
import json
import uuid

from .config import PROJECT_ROOT
from .inference import GuangmaiPredictor


@dataclass
class EdgeRuntime:
    edge_id: str
    online: bool = True
    cache_dir: Path = field(default_factory=lambda: PROJECT_ROOT / "edge_cache")

    def __post_init__(self) -> None:
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.predictor = GuangmaiPredictor()
        self.cache_file = self.cache_dir / f"{self.edge_id}_events.jsonl"

    def infer(self, payload: Dict[str, object]) -> Dict[str, object]:
        payload = dict(payload)
        payload.setdefault("edge_id", self.edge_id)
        result = self.predictor.predict_one(payload)
        event = {
            "event_id": f"EDGE-{uuid.uuid4().hex[:10].upper()}",
            "edge_id": self.edge_id,
            "online": self.online,
            "cached": not self.online or result["risk_level"] in ["blue", "yellow", "orange", "red"],
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "input_summary": {
                "device_id": payload.get("device_id"),
                "distance_km": payload.get("distance_km"),
                "facility_type": payload.get("facility_type"),
            },
            "prediction": result,
        }
        if event["cached"]:
            self._append_cache(event)
        return event

    def _append_cache(self, event: Dict[str, object]) -> None:
        with self.cache_file.open("a", encoding="utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")

    def sync_cache(self) -> Dict[str, object]:
        if not self.cache_file.exists():
            return {"edge_id": self.edge_id, "synced": 0, "message": "no cache"}
        lines = self.cache_file.read_text(encoding="utf-8").splitlines()
        backup = self.cache_file.with_suffix(".synced.jsonl")
        with backup.open("a", encoding="utf-8") as f:
            for line in lines:
                f.write(line + "\n")
        self.cache_file.unlink(missing_ok=True)
        return {"edge_id": self.edge_id, "synced": len(lines), "backup": str(backup)}
