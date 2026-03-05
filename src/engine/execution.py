def execution_ok(spread_pct: float, slippage_pct: float, depth_ok: bool, max_spread_pct: float, max_slippage_pct: float) -> tuple[bool, str]:
    if spread_pct > max_spread_pct:
        return False, "spread_too_wide"
    if slippage_pct > max_slippage_pct:
        return False, "slippage_exceeded"
    if not depth_ok:
        return False, "insufficient_depth"
    return True, "ok"
