"""Run the two preserved models and expose their unsupported interface."""
import argparse
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--wacc', type=float, default=0.10, help='Adobe WACC as decimal')
    args = parser.parse_args()
    adobe = load('adobe', ROOT / 'Project 1' / 'adobe_project1.py')
    portfolio = load('portfolio', ROOT / 'Project 2' / 'portfolio.py')
    inputs = dict(adobe.BASE_INPUTS, wacc=args.wacc)
    _, valuation = adobe.project_and_value(inputs)
    sleeves, corr = portfolio.estimate_from_prices(str(ROOT / 'Project 2' / 'prices.csv'))
    sleeves['SGOV']['reserve_eligible'] = True
    result = portfolio.search_lowest_risk_mix(sleeves, corr, .065, .03)
    print('CAPSTONE | historical inputs; education, not investment advice')
    print(f'Adobe: as of {adobe.VALUATION_DATE}; WACC {args.wacc:.2%}; value ${valuation["per_share"]:.2f}/share; saved close ${adobe.MARKET_PRICE:.2f}/share')
    if result is None:
        print('Portfolio: no feasible mix')
    else:
        print('Portfolio (prices through September 2026): ' + ' / '.join(f'{name} {weight:.0%}' for name, weight in result['weights'].items()))
        print(f'Estimated annual gross return {result["return"]:.2%}; annual volatility {result["volatility"]:.2%}; reserve {result["reserve_eligible_weight"]:.0%}')
        print(f'Illustrative net return after 0.20 percentage-point cost: {result["return"] - .002:.2%}; objective 6.50%')
    print('INTERFACE BLOCKED: Adobe USD/share is not an ETF expected return; no translation or Adobe sleeve is specified.')
    print('ACTION: defer funded action; permit research-only paper pilot. SYSTEM: revise; no decision-use approval.')

if __name__ == '__main__':
    main()
