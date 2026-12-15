"""Charts for the CBAM calculator. Run: python charts.py"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import cbam

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'outputs')
GREEN, GOLD, BLUE, RUST, GREY = '#1f6f4a', '#e0a21b', '#5b8fb9', '#b5523b', '#8c8c8c'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.titlesize': 13, 'axes.titleweight': 'bold',
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': GREY, 'axes.grid': True,
    'grid.color': '#e6e6e6', 'axes.axisbelow': True, 'figure.dpi': 160, 'savefig.bbox': 'tight',
    'legend.frameon': False,
})
Y = cbam.YEARS


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def fig1_ingot_cost():
    a = cbam.run().query("cn == '7601 10'").set_index('year').cost_eur_per_t
    df = cbam.run(basis='default').query("cn == '7601 10'").set_index('year').cost_eur_per_t
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(Y, df.values, marker='o', color=RUST, label='Default values with mark-up')
    ax.plot(Y, a.values, marker='o', color=GREEN, label='Actual data')
    for y in (2026, 2030, 2034):
        ax.annotate(f'EUR {df[y]:,.0f}', (y, df[y]), textcoords='offset points', xytext=(0, 8), ha='center', fontsize=9, color=RUST)
        ax.annotate(f'EUR {a[y]:,.0f}', (y, a[y]), textcoords='offset points', xytext=(0, -16), ha='center', fontsize=9, color=GREEN)
    ax.set_ylabel('EUR per tonne of ingot'); ax.set_ylim(0, df.max() * 1.15)
    ax.set_title('CBAM cost per tonne of Hindalco primary ingot, 2026 to 2034')
    ax.legend(loc='upper left')
    save(fig, 'fig1_ingot_cost.png')


def fig2_emissions_build():
    d = cbam.load(); I = d['I']
    see, parts = cbam.actual_see(d)
    fig, ax = plt.subplots(figsize=(9, 5))
    left = 0
    for k, lab, col in (('anode', 'Anode CO2', GREEN), ('pfc', 'PFC', BLUE), ('fuel', 'Other fuels', GOLD)):
        ax.barh(1, parts[k], left=left, color=col, label=f'{lab} {parts[k]:.3f}'); left += parts[k]
    ax.barh(0, I['india_default_7601'], color=GREY, label=f"India default {I['india_default_7601']:.3f}")
    bm = d['goods'].set_index('cn').loc['7601 10', 'benchmark']
    ax.axvline(bm, color=RUST, ls='--'); ax.text(bm - 0.03, 0.55, f'Benchmark {bm:.3f}', color=RUST, fontsize=9, ha='right')
    ax.text(see['7601 10'] + 0.03, 1, f"{see['7601 10']:.3f}", va='center', fontsize=10)
    ax.set_yticks([0, 1], ['Default value', 'Actual data'])
    ax.set_xlim(0, 2.4); ax.set_xlabel('tCO2e per tonne of primary ingot (direct only)')
    ax.set_title('Primary ingot: actual direct emissions against the default and benchmark')
    ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.42), ncol=2)
    save(fig, 'fig2_emissions_build.png')


def fig3_goods():
    a = cbam.run().query('year == 2030').set_index('cn')
    df = cbam.run(basis='default').query('year == 2030').set_index('cn')
    names = {'7601 10': 'Ingot (7601)', '7606': 'Sheet (7606)', '7607': 'Foil (7607)'}
    x = np.arange(3); w = 0.36
    fig, ax = plt.subplots(figsize=(9, 5))
    b1 = ax.bar(x - w / 2, a.cost_eur_per_t, w, color=GREEN, label='Actual data')
    b2 = ax.bar(x + w / 2, df.cost_eur_per_t, w, color=RUST, label='Default values with mark-up')
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 6, f'EUR {b.get_height():,.0f}', ha='center', fontsize=9)
    ax.set_xticks(x, [names[c] for c in a.index]); ax.set_ylabel('EUR per tonne, 2030')
    ax.set_ylim(0, df.cost_eur_per_t.max() * 1.15)
    ax.set_title('2030 cost per tonne: defaults hit rolled products hardest')
    ax.legend(loc='upper left')
    save(fig, 'fig3_goods_2030.png')


def fig4_schedule():
    d = cbam.load(); s = d['schedule']
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.step(s.year, s.cbam_factor * 100, where='mid', color=GREEN, marker='o', label='Law today (Directive 2003/87/EC)')
    ax.step(s.year, s.cbam_factor_proposed * 100, where='mid', color=GOLD, marker='o', ls='--', label='Proposal COM(2026) 616')
    ax.set_ylabel('Free allocation kept (CBAM factor, %)'); ax.set_ylim(0, 105)
    ax.set_title('Free allocation phase-out: what shrinks the benchmark deduction')
    ax.legend(loc='lower left')
    save(fig, 'fig4_schedule.png')


def fig5_sensitivity():
    s, base = cbam.sensitivity()
    s = s.iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 5))
    yv = np.arange(len(s))
    ax.barh(yv, s.low / 1e3, color=BLUE); ax.barh(yv, s.high / 1e3, color=RUST)
    ax.set_yticks(yv, s.driver); ax.axvline(0, color='black', lw=0.8)
    for yi, lo, hi in zip(yv, s.low, s.high):
        if hi: ax.text(hi / 1e3 + 40, yi, f'+{hi / 1e3:,.0f}k', va='center', fontsize=9)
        if lo: ax.text(lo / 1e3 - 40, yi, f'{lo / 1e3:,.0f}k', va='center', ha='right', fontsize=9)
    ax.set_xlabel(f'Change in 2030 importer cost, EUR thousands (base EUR {base / 1e6:.2f} m)')
    ax.set_xlim(-1100, 3500)
    ax.set_title('What moves the 2030 bill')
    save(fig, 'fig5_sensitivity.png')


def fig6_scope_gap():
    d = cbam.load(); I = d['I']
    see, _ = cbam.actual_see(d); ind, _ = cbam.indirect_hyp(d)
    other = I['hindalco_al_ghg_intensity'] - see['7601 10'] - ind
    fig, ax = plt.subplots(figsize=(9, 4.2))
    left = 0
    for v, lab, col in ((see['7601 10'], 'Smelter direct (in CBAM today)', GREEN), (ind, 'Smelter power (indirect, outside CBAM)', GOLD),
                        (other, 'Alumina, refining and rest of chain', GREY)):
        ax.barh(0, v, left=left, color=col, label=f'{lab}: {v:.1f}'); left += v
    ax.set_yticks([]); ax.set_xlabel('tCO2e per tonne of aluminium')
    ax.set_title(f"CBAM sees {see['7601 10'] / I['hindalco_al_ghg_intensity']:.0%} of Hindalco's {I['hindalco_al_ghg_intensity']} t per tonne")
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.3), ncol=1)
    save(fig, 'fig6_scope_gap.png')


if __name__ == '__main__':
    for f in (fig1_ingot_cost, fig2_emissions_build, fig3_goods, fig4_schedule, fig5_sensitivity, fig6_scope_gap):
        f()
    print('charts ok')
