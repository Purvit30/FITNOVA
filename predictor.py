from typing import Dict
from datetime import datetime, timedelta


class Predictor:
    """Prototype predictor and anomaly detector.

    Replace with training pipelines and persisted models.
    """

    def __init__(self):
        pass

    def predict_risk(self, user_id: int) -> Dict:
        # Very simple rule-based heuristic predictions for prototype
        # In practice, load a trained model and return probabilities / explanations.
        return {
            "user_id": user_id,
            "cardio_risk": 0.12,
            "sleep_deficit_risk": 0.34,
            "anomaly_flags": ["none"]
        }

    def detect_anomalies(self, sample: Dict) -> Dict:
        flags = []
        hr = sample.get('heart_rate')
        if hr and (hr > 120 or hr < 40):
            flags.append('abnormal_heart_rate')
        if sample.get('sleep_hours') and sample['sleep_hours'] < 4:
            flags.append('severe_sleep_deficit')
        return {"flags": flags}
