"""Baseline SARIMA pour l'exemple de prévision."""


def forecast_baseline(history: list[float], horizon: int = 24) -> list[float]:
    if not history:
        return [0.0] * horizon
    return [history[-1]] * horizon
