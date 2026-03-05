def compute_score(regime: str, execution_score: float, edge_score: float, trend_score: float, liquidity_score: float) -> float:
    regime_score = 75.0 if regime == "TREND" else 60.0 if regime == "RANGE" else 44.0
    total = 0.10*regime_score + 0.25*execution_score + 0.40*edge_score + 0.15*trend_score + 0.10*liquidity_score
    return round(total, 2)
