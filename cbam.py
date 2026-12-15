"""CBAM embedded emissions and certificate cost for aluminium goods from Hindalco (public data).

Rules: Regulation (EU) 2023/956 (CBAM), as amended by Regulation (EU) 2025/2083;
Implementing Regulations (EU) 2025/2620 (free allocation adjustment), 2025/2621 (default values,
corrected by 2026/1740), 2025/2547 (embedded emissions) and 2025/2548 (certificate price).
Aluminium goods carry direct emissions only (Regulation 2023/956, Annex II).
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
YEARS = list(range(2026, 2035))


def load():
    d = {k: pd.read_csv(f'{ROOT}/data/{k}.csv', dtype={'cn': str, 'precursor': str}, keep_default_na=False)
         for k in ('inputs', 'goods', 'schedule', 'assumptions')}
    d['I'] = {r.item: float(r.value) for r in d['inputs'].itertuples()}
    d['A'] = {r.id: (float(r.value) if r.unit != 'label' else r.value) for r in d['assumptions'].itertuples()}
    return d


def price_path(d, case='central', override=None):
    I, A = d['I'], d['A']
    p26 = (I['cbam_price_q1_2026'] + I['cbam_price_q2_2026'] + I['cbam_price_q3_2026'] + A['A8']) / 4
    later = {'central': A['A7'], 'low': A['A12'], 'high': A['A13']}[case]
    if override is not None:
        later = override
    return {y: (p26 if y == 2026 else later) for y in YEARS}


def actual_see(d, o=None):
    """Specific embedded emissions from actual (public plus assumed) data, tCO2e/t, direct only."""
    o = o or {}
    I, A = d['I'], d['A']
    anode = o.get('anode', I['ipcc_t1_prebake'])
    pfc = o.get('pfc', I['hindalco_pfc_intensity'])
    fuel = o.get('fuel', A['A4'])
    see = {'7601 10': anode + pfc + fuel}
    ratio = o.get('ratio', A['A11'])
    see['7606'] = A['A9'] * o.get('proc', 1) + ratio * see['7601 10']
    see['7607'] = A['A10'] * o.get('proc', 1) + ratio * see['7606']
    parts = {'anode': anode, 'pfc': pfc, 'fuel': fuel}
    return see, parts


def tier2_check(d):
    """Tier 2 anode CO2 (IAI 2006 Eq.1) plus baking extras, to cross-check the Tier 1 factor."""
    I, A = d['I'], d['A']
    return A['A5'] * (1 - I['iai_anode_sulphur'] / 100 - I['iai_anode_ash'] / 100) * 44 / 12 + A['A6']


def indirect_hyp(d):
    """Hypothetical indirect emissions per t primary aluminium from captive coal power."""
    I, A = d['I'], d['A']
    ef = I['hindalco_heat_rate'] * 4.1868 / 1000 * I['ipcc_coal_ef'] / 1000  # tCO2/MWh
    return A['A15'] * ef, ef


def run(basis='actual', schedule='current', price='central', indirect=False, o=None, price_override=None):
    """Per-tonne and annual CBAM cost for each good and year.
    basis: 'actual' or 'default'. schedule: 'current' or 'proposed'.
    """
    d = load(); I, A = d['I'], d['A']; o = o or {}
    g = d['goods'].set_index('cn')
    sch = d['schedule'].set_index('year')
    pp = price_path(d, price, price_override)
    see_act, _ = actual_see(d, o)
    ind, _ = indirect_hyp(d)
    rows = []
    for y in YEARS:
        f = sch.loc[y, 'cbam_factor' if schedule == 'current' else 'cbam_factor_proposed']
        mk = sch.loc[y, 'markup']
        for cn, r in g.iterrows():
            vol = A[{'7601 10': 'A1', '7606': 'A2', '7607': 'A3'}[cn]]
            bm = r.benchmark * o.get('bm', 1)
            if basis == 'default':
                see = r.india_default * (1 + mk)
            else:
                see = see_act[cn]
            if indirect and y >= A['A17']:
                mult = {'7601 10': 1, '7606': A['A11'], '7607': A['A11'] ** 2}[cn]
                see = see + ind * mult
            faa = f * I['cscf'] * bm
            net = max(0.0, see - faa - A['A14'] / pp[y])
            cost = net * pp[y]
            rows.append(dict(year=y, cn=cn, good=r.good, volume_t=vol, see=see, cbam_factor=f, benchmark=bm,
                             faa=faa, net_t_per_t=net, price=pp[y], cost_eur_per_t=cost,
                             certificates=net * vol, cost_eur=cost * vol))
    return pd.DataFrame(rows)


SCENARIOS = {
    'actual': dict(basis='actual'),
    'default': dict(basis='default'),
    'actual_proposed': dict(basis='actual', schedule='proposed'),
    'actual_low': dict(basis='actual', price='low'),
    'actual_high': dict(basis='actual', price='high'),
    'actual_indirect': dict(basis='actual', indirect=True),
}
LABELS = {'actual': 'Actual data, current law', 'default': 'Default values with mark-up',
          'actual_proposed': 'Actual data, proposed slower phase-out', 'actual_low': 'Actual data, low price (EUR 65)',
          'actual_high': 'Actual data, high price (EUR 130)', 'actual_indirect': 'Actual data, indirect added from 2030 (hypothetical)'}


def summary(write=False):
    rows = []
    for k, kw in SCENARIOS.items():
        df = run(**kw)
        a = df.groupby('year').cost_eur.sum()
        p = df[df.cn == '7601 10'].set_index('year').cost_eur_per_t
        rows.append(dict(scenario=k, label=LABELS[k], cost_2026_eur=a[2026], cost_2030_eur=a[2030], cost_2034_eur=a[2034],
                         cost_total_eur=a.sum(), ingot_2026_eur_t=p[2026], ingot_2030_eur_t=p[2030], ingot_2034_eur_t=p[2034]))
    s = pd.DataFrame(rows)
    if write:
        s.to_csv(f'{ROOT}/outputs/scenarios.csv', index=False)
    return s


SENS = [
    ('CBAM price 2027 on (EUR 65 to 130)', dict(price='low'), dict(price='high')),
    ('Phase-out schedule (proposed vs current)', dict(schedule='proposed'), None),
    ('Anode factor (+/-10%)', dict(o={'anode': 1.44}), dict(o={'anode': 1.76})),
    ('PFC intensity (+/-50%)', dict(o={'pfc': 0.088}), dict(o={'pfc': 0.264})),
    ('Other fuels (0 to 0.16)', dict(o={'fuel': 0.0}), dict(o={'fuel': 0.16})),
    ('Benchmark (+/-5%)', dict(o={'bm': 1.05}), dict(o={'bm': 0.95})),
    ('Default values instead of actual', None, dict(basis='default')),
]


def sensitivity(year=2030, write=False):
    """Effect on the importer's total cost in one year, actual data base case."""
    base = run().query('year == @year').cost_eur.sum()
    rows = []
    for name, lo, hi in SENS:
        v_lo = run(**lo).query('year == @year').cost_eur.sum() if lo else base
        v_hi = run(**hi).query('year == @year').cost_eur.sum() if hi else base
        rows.append(dict(driver=name, low=v_lo - base, high=v_hi - base, swing=abs(v_hi - v_lo)))
    s = pd.DataFrame(rows).sort_values('swing', ascending=False).reset_index(drop=True)
    if write:
        s.to_csv(f'{ROOT}/outputs/sensitivity_{year}.csv', index=False)
    return s, base


def checks():
    d = load(); I = d['I']
    out = []
    dft = run(basis='default')
    v = dft[dft.cn == '7601 10'].set_index('year').see
    out.append(('Default with mark-up 2026 = 2.057', abs(v[2026] - 2.057) < 0.0005))
    out.append(('Default with mark-up 2027 = 2.244', abs(v[2027] - 2.244) < 0.0005))
    out.append(('Default with mark-up 2028 = 2.431', abs(v[2028] - 2.431) < 0.0005))
    a = run()
    out.append(('Free allocation adjustment is zero in 2034', (a[a.year == 2034].faa == 0).all()))
    out.append(('Net certificates never negative', (a.net_t_per_t >= 0).all()))
    t2 = tier2_check(d)
    out.append(('Tier 2 anode cross-check within 10% of Tier 1', abs(t2 / I['ipcc_t1_prebake'] - 1) < 0.10))
    see, parts = actual_see(d)
    out.append(('Ingot actual emissions are the sum of parts', abs(see['7601 10'] - sum(parts.values())) < 1e-9))
    out.append(('Every import volume is above the de minimis threshold', (d['goods'].volume_t > I['de_minimis_t']).all()))
    out.append(('Cost rises each year under current law', a.groupby('year').cost_eur.sum().is_monotonic_increasing))
    ind, ef = indirect_hyp(d)
    out.append(('Direct plus hypothetical indirect is below reported Scope 1+2 intensity',
                see['7601 10'] + ind < I['hindalco_al_ghg_intensity']))
    out.append(('Goods volumes match assumptions', list(d['goods'].volume_t) == [d['A']['A1'], d['A']['A2'], d['A']['A3']]))
    return out


if __name__ == '__main__':
    d = load()
    for k, kw in SCENARIOS.items():
        run(**kw).to_csv(f'{ROOT}/outputs/annual_{k}.csv', index=False)
    print(summary(write=True).round(1).to_string())
    print(sensitivity(write=True)[0].round(0).to_string())
    see, parts = actual_see(d); print('see', {k: round(v, 3) for k, v in see.items()}, parts)
    print('tier2', round(tier2_check(d), 3), 'indirect', [round(x, 3) for x in indirect_hyp(d)])
    c = checks(); print(f"{sum(x[1] for x in c)} of {len(c)} checks pass")
    for x in c:
        if not x[1]: print('FAIL', x[0])
