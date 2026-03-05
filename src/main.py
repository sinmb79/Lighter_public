import json
from pathlib import Path
from src.engine.regime import classify_regime
from src.engine.risk import hard_risk_ok
from src.engine.scorecard import compute_score


def load_cfg():
    p = Path('config/local.json')
    if not p.exists():
        p = Path('config/config.example.json')
    return json.loads(p.read_text(encoding='utf-8'))


def run_once():
    cfg = load_cfg()
    if not cfg.get('trading_enabled', False):
        return {'status': 'paused', 'reason': 'trading_enabled=false'}

    regime = classify_regime(22.0, 1.2, [1.0,1.1,1.3], 0.4, 1.0)
    ok, reason = hard_risk_ok(1.0, float(cfg['risk']['position_risk_pct']), regime)
    if not ok:
        return {'status':'blocked','reason':reason,'regime':regime}

    score = compute_score(regime, execution_score=72, edge_score=63, trend_score=68, liquidity_score=80)
    if score < float(cfg['scorecard']['entry_score_min']):
        return {'status':'blocked','reason':'score_below','score':score,'regime':regime}

    return {'status':'paper_signal','regime':regime,'score':score}


if __name__ == '__main__':
    print(run_once())
