{
  "project": {
    "name": "光脉智联机器学习识别层",
    "version": "1.0.0",
    "random_seed": 20260704
  },
  "dataset": {
    "total_windows": 9000,
    "train_windows": 5760,
    "validation_windows": 1620,
    "test_windows": 1620,
    "label_distribution": {
      "normal": 4056,
      "construction_disturbance": 1490,
      "leakage_suspected": 1289,
      "structural_deformation": 943,
      "temperature_anomaly": 689,
      "device_anomaly": 533
    },
    "source_distribution": {
      "simulated_normal": 3321,
      "pseudo_label": 1319,
      "simulated_construction": 1195,
      "simulated_leakage": 1005,
      "simulated_deformation": 723,
      "simulated_temperature": 530,
      "manual_verified": 504,
      "simulated_device_fault": 403
    }
  },
  "classification": {
    "validation_accuracy": 0.9746913580246913,
    "test_accuracy": 0.9734567901234568,
    "test_macro_f1": 0.9641936242267947,
    "test_macro_recall": 0.9519670652656091,
    "key_event_recall": 0.967562794546537,
    "report": {
      "construction_disturbance": {
        "precision": 0.9660377358490566,
        "recall": 0.9552238805970149,
        "f1-score": 0.9606003752345216,
        "support": 268.0
      },
      "device_anomaly": {
        "precision": 0.9882352941176471,
        "recall": 0.875,
        "f1-score": 0.9281767955801105,
        "support": 96.0
      },
      "leakage_suspected": {
        "precision": 0.991304347826087,
        "recall": 0.9827586206896551,
        "f1-score": 0.987012987012987,
        "support": 232.0
      },
      "normal": {
        "precision": 0.9681274900398407,
        "recall": 0.9986301369863013,
        "f1-score": 0.983142279163857,
        "support": 730.0
      },
      "structural_deformation": {
        "precision": 0.9704142011834319,
        "recall": 0.9647058823529412,
        "f1-score": 0.967551622418879,
        "support": 170.0
      },
      "temperature_anomaly": {
        "precision": 0.9830508474576272,
        "recall": 0.9354838709677419,
        "f1-score": 0.9586776859504132,
        "support": 124.0
      },
      "accuracy": 0.9734567901234568,
      "macro avg": {
        "precision": 0.9778616527456151,
        "recall": 0.9519670652656091,
        "f1-score": 0.9641936242267947,
        "support": 1620.0
      },
      "weighted avg": {
        "precision": 0.9736747513293249,
        "recall": 0.9734567901234568,
        "f1-score": 0.9732015793729825,
        "support": 1620.0
      }
    }
  },
  "risk_regression": {
    "validation_mae": 1.6324708689569505,
    "test_mae": 1.6387493553063457,
    "test_rmse": 2.424690118040135
  },
  "calibration": {
    "calibration_mae": 0.04421222538225464,
    "calibration_rmse": 0.06335397379892016,
    "calibration_records": 160
  },
  "feature_columns": [
    "distance_km",
    "window_seconds",
    "temperature_mean",
    "temperature_max",
    "temperature_slope",
    "strain_mean",
    "strain_delta",
    "strain_trend",
    "vibration_peak",
    "vibration_rms",
    "vibration_energy",
    "vibration_impulse_count",
    "acoustic_mean",
    "acoustic_peak",
    "acoustic_energy",
    "acoustic_persistence",
    "dominant_frequency",
    "spatial_gradient",
    "spatial_width",
    "local_noise_baseline",
    "facility_weight",
    "key_area_weight",
    "device_confidence",
    "device_id",
    "edge_id",
    "facility_type",
    "channel_id",
    "source_type"
  ],
  "classes": [
    "construction_disturbance",
    "device_anomaly",
    "leakage_suspected",
    "normal",
    "structural_deformation",
    "temperature_anomaly"
  ]
}