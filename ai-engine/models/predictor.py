from typing import Dict, Any


def predict_production(features: Dict[str, Any]) -> float:
    """Dummy predictor placeholder."""
    return float(features.get("quantity", 0)) * 1.05
