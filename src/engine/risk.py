def hard_risk_ok(leverage: float, risk_pct: float, regime: str) -> tuple[bool, str]:
    if leverage > 2.0:
        return False, "max_leverage_exceeded"
    if risk_pct > 0.08:
        return False, "position_risk_too_high"
    return True, "ok"
