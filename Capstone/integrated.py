"""Educational Adobe valuation gate and ETF paper-portfolio overlay."""
import argparse
import math
from run import ROOT, load

MARGIN_THRESHOLD = 0.20  # Project assumption, not an empirically calibrated rule.
MAX_ADOBE_WEIGHT = 0.05  # Project assumption; cap, not sizing optimization.
COST_STRESS = 0.002
OBJECTIVE = 0.065
RESERVE_MINIMUM = 0.03


def assess_adobe(value, price, vti_weight):
    """Return an illustrative VTI-funded position; no post-overlay return is inferred."""
    if not all(math.isfinite(x) for x in (value, price, vti_weight)):
        raise ValueError('Inputs must be finite.')
    if value <= 0 or price <= 0 or not 0 <= vti_weight <= 1:
        raise ValueError('Value and price must be positive; VTI weight must be between 0 and 1.')
    margin = (value - price) / value
    eligible = margin >= MARGIN_THRESHOLD
    return {'margin': margin, 'eligible': eligible,
            'adobe_weight': min(MAX_ADOBE_WEIGHT, vti_weight) if eligible else 0.0}


def calculate_case(wacc=0.10):
    """Calculate the historical issuer screen and ETF-only base case."""
    if not math.isfinite(wacc):
        raise ValueError('WACC must be finite')
    adobe = load('adobe', ROOT / 'Project 1' / 'adobe_project1.py')
    portfolio = load('portfolio', ROOT / 'Project 2' / 'portfolio.py')
    _, valuation = adobe.project_and_value(dict(adobe.BASE_INPUTS, wacc=wacc))
    sleeves, corr = portfolio.estimate_from_prices(str(ROOT / 'Project 2' / 'prices.csv'))
    sleeves['SGOV']['reserve_eligible'] = True
    base = portfolio.search_lowest_risk_mix(sleeves, corr, OBJECTIVE, RESERVE_MINIMUM)
    if base is None:
        raise ValueError('No feasible ETF-only base mix under the stated inputs')
    gate = assess_adobe(valuation['per_share'], adobe.MARKET_PRICE, base['weights']['VTI'])
    weights = dict(base['weights'])
    weights['VTI'] -= gate['adobe_weight']
    return {'valuation': valuation, 'price': adobe.MARKET_PRICE, 'base': base,
            'gate': gate, 'overlay_weights': weights, 'wacc': wacc}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wacc', type=float, default=0.10, help='Adobe discount rate as decimal; sensitivity, not a forecast')
    args = parser.parse_args()
    try:
        case = calculate_case(args.wacc)
    except ValueError as exc:
        parser.error(str(exc))
    valuation, base, gate = case['valuation'], case['base'], case['gate']
    weights = case['overlay_weights']
    print('Historical case; AI assisted development; education, not investment advice.')
    print('Decision date: 2026-10-22 research snapshot; Adobe close 2026-09-24; ETF data downloaded 2026-10-22 through September 2026.')
    print(f"Adobe value ${valuation['per_share']:.2f}/share; saved close ${adobe.MARKET_PRICE:.2f}/share; WACC {args.wacc:.2%}; margin of safety {gate['margin']:.2%} vs assumed {MARGIN_THRESHOLD:.0%} gate.")
    base_weights = '/'.join(f"{base['weights'][s]:.0%}" for s in ('VTI', 'VXUS', 'BND', 'SGOV'))
    print(f"ETF-only base VTI/VXUS/BND/SGOV: {base_weights}; gross {base['return']:.2%}; volatility {base['volatility']:.2%}; illustrative net {base['return']-COST_STRESS:.2%} after {COST_STRESS:.2%} cost.")
    print('Adobe gate: ' + ('PASS — paper candidate only' if gate['eligible'] else 'FAIL — no direct Adobe candidate'))
    print('Illustrative overlay VTI/VXUS/BND/SGOV/ADBE: ' + '/'.join([*(f'{weights[s]:.0%}' for s in ('VTI','VXUS','BND','SGOV')), f"{gate['adobe_weight']:.0%}"]))
    print('The overlay transfers weight from VTI; VTI may already contain ADBE. Total look-through exposure is unknown.')
    print('Overlay return, volatility, correlation, costs and mandate compliance are UNKNOWN; no post-overlay optimizer claim.')
    print('ACTION: no funded trade; paper research only. SYSTEM: REVISE before decision use.')

if __name__ == '__main__':
    main()
