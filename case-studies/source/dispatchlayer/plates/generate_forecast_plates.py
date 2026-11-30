#!/usr/bin/env python3
"""Scientific plates from DispatchLayer source functions and private executed examples.

Run with the reference checkout and the two probe-result JSON files available.
The script preserves the source tree and writes only sibling vector/raster plates.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import fitz
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator
import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[4]
parser = argparse.ArgumentParser()
parser.add_argument('--source', type=Path, default=WORKSPACE / 'reference-dispatchlayer')
parser.add_argument('--forecast-data', type=Path, default=WORKSPACE / 'dispatch-forecast-example-results.json')
parser.add_argument('--spectral-data', type=Path, default=WORKSPACE / 'dispatch-spectral-example-results.json')
args = parser.parse_args()
for package in ('domain', 'predictive', 'forecasting'):
    sys.path.insert(0, str(args.source / 'packages' / package / 'src'))
from dispatchlayer_forecasting.wind_power_curve import wind_power_output_kw
from dispatchlayer_forecasting.solar_irradiance_model import solar_output_kw

DATA = json.loads(args.forecast_data.read_text())
SPECTRAL = json.loads(args.spectral_data.read_text())
PAPER = '#fcfbf8'
INK = '#263944'
BLUE = '#285A70'
MULBERRY = '#7C4A64'
COPPER = '#B7893F'
RULE = '#D9DCE3'
MUTED = '#61727B'
WIDTH_PT, HEIGHT_PT = 528, 225
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9.5,
    'axes.titlesize': 10.5, 'axes.labelsize': 9.5,
    'xtick.labelsize': 9.5, 'ytick.labelsize': 9.5,
    'legend.fontsize': 9.5, 'text.color': INK,
    'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': INK,
    'axes.edgecolor': RULE, 'axes.facecolor': PAPER,
    'figure.facecolor': PAPER, 'savefig.facecolor': PAPER,
    'pdf.fonttype': 42, 'ps.fonttype': 42, 'svg.fonttype': 'none',
    'axes.unicode_minus': True, 'path.simplify': False,
})

def figure(title: str):
    fig = plt.figure(figsize=(WIDTH_PT / 72, HEIGHT_PT / 72), dpi=144)
    fig.text(.035, .945, title, fontsize=12, weight='bold', va='center')
    fig.add_artist(Line2D([.035, .97], [.895, .895], transform=fig.transFigure,
        color=RULE, linewidth=.7))
    return fig

def axes(fig, rect, ygrid=True):
    ax = fig.add_axes(rect)
    ax.spines[['top', 'right']].set_visible(False)
    for spine in ('left', 'bottom'):
        ax.spines[spine].set_linewidth(.7)
    ax.tick_params(axis='both', length=3, width=.6, pad=3)
    ax.set_axisbelow(True)
    if ygrid:
        ax.grid(axis='y', color=RULE, linewidth=.5)
    return ax

def export(fig, name):
    path = HERE / name
    fig.savefig(path.with_suffix('.pdf'), metadata={'Title': name, 'Author': 'Sarah Mackenzie Walsh', 'CreationDate': None, 'ModDate': None})
    fig.savefig(path.with_suffix('.svg'), metadata={'Date': None})
    with fitz.open(path.with_suffix('.pdf')) as doc:
        assert abs(doc[0].rect.width - WIDTH_PT) < .01
        assert abs(doc[0].rect.height - HEIGHT_PT) < .01
        assert not doc[0].get_images(), 'Plate must stay vector'
        spans = [s for b in doc[0].get_text('dict')['blocks'] if 'lines' in b for ln in b['lines'] for s in ln['spans']]
        assert min(s['size'] for s in spans if s['text'].strip()) >= 9.45
        doc[0].get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(path.with_suffix('.png'))
    plt.close(fig)
    print(name)

def physical_curves():
    fig = figure('Resource conditions become modeled power')
    wind = axes(fig, [.10, .29, .36, .50])
    solar = axes(fig, [.59, .29, .37, .50])
    wind.set_title('Wind · 100 MW capacity', loc='left', pad=8)
    solar.set_title('Solar · 50 MW capacity', loc='left', pad=8)
    v = np.linspace(0, 25, 800, endpoint=False)
    wind.plot(v, [wind_power_output_kw(float(x), 100000) / 1000 for x in v], color=BLUE, lw=1.8)
    wind.plot([25, 30], [0, 0], color=BLUE, lw=1.8)
    wind.plot([25, 25], [0, 100], color=BLUE, lw=.8, linestyle=(0,(2,2)))
    wind.scatter([25], [100], s=22, facecolors=PAPER, edgecolors=BLUE, linewidths=1, zorder=4)
    wind.scatter([25], [0], s=22, color=BLUE, zorder=4, clip_on=False)
    for x in (3, 12):
        wind.axvline(x, color=RULE, lw=.7, linestyle=(0,(3,3)))
    wind.set(xlim=(0, 30), ylim=(0, 108), xticks=[0, 3, 12, 25, 30], yticks=[0, 50, 100],
        xlabel='Wind speed (m/s)', ylabel='Modeled power (MW)')
    g = np.linspace(0, 1200, 300)
    for t, color in [(5, BLUE), (25, COPPER), (45, MULBERRY)]:
        solar.plot(g, [solar_output_kw(float(x), t, 50000) / 1000 for x in g], lw=1.8, color=color, label=f'{t}°C')
    solar.set(xlim=(0, 1200), ylim=(0, 45), xticks=[0, 400, 800, 1200], yticks=[0, 20, 40],
        xlabel='Irradiance (W/m²)')
    solar.legend(loc='upper left', frameon=False, ncol=3, handlelength=1.5, handletextpad=.4,
        columnspacing=.7, bbox_to_anchor=(-.015, -.42), borderaxespad=0)
    fig.text(.045, .065, '3 m/s cut-in · 12 rated · 25 cut-out', fontsize=9.5)
    fig.text(.59, .115, 'Air temperature; loss 14%; DC/AC 1.2', fontsize=9.5)
    export(fig, 'forecast-physical-curves')

def monthly_holdout():
    d = next(x for x in DATA['monthly_views'] if x['site_id'] == 'solar_albuquerque_1')
    rows = d['holdout_months']
    fig = figure('A seasonal estimate meets a held-out year')
    fig.text(.035, .855, 'Albuquerque · 50 MW solar · 43,800 hourly records', fontsize=9.5)
    # A literal date partition, not a computational flowchart.
    fig.add_artist(Rectangle((.13, .745), .664, .065, transform=fig.transFigure,
        facecolor=BLUE, alpha=.12, edgecolor='none'))
    fig.add_artist(Rectangle((.794, .745), .166, .065, transform=fig.transFigure,
        facecolor=MULBERRY, alpha=.15, edgecolor='none'))
    fig.text(.462, .7775, '2021–2024 training months', ha='center', va='center', fontsize=9.5, color=BLUE)
    fig.text(.877, .7775, '2025 holdout', ha='center', va='center', fontsize=9.5, color=MULBERRY)
    ax = axes(fig, [.13, .265, .83, .375])
    x = np.arange(12)
    actual = np.array([r['actual_modeled_mwh'] for r in rows]) / 1000
    projected = np.array([r['projected_mwh'] for r in rows]) / 1000
    ax.plot(x, projected, color=COPPER, lw=1.6, linestyle=(0,(4,2)), marker='s', markersize=3.2, label='Training estimate')
    ax.plot(x, actual, color=BLUE, lw=1.7, marker='o', markersize=3.6, label='2025 modeled energy')
    missed = [i for i,r in enumerate(rows) if r['hit_le_6pct'] is False]
    ax.scatter(missed, actual[missed], s=33, color=MULBERRY, edgecolor=PAPER, lw=.7, zorder=5)
    ax.set(xlim=(-.4, 11.4), xticks=x, xticklabels=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'], ylabel='Energy (GWh)')
    ax.set(ylim=(2.9, 8.25), yticks=[4, 6, 8])
    ax.legend(loc='lower left', bbox_to_anchor=(-.005, 1.035), frameon=False, ncol=2,
        columnspacing=1.7, handlelength=2.4, borderaxespad=0)
    fig.text(.035, .14, 'Error %', fontsize=9.5, color=MUTED, va='center')
    for i, r in enumerate(rows):
        xpos=.13 + .83 * ((i + .4) / 11.8)
        fig.text(xpos, .14, f"{r['error_pct']:.1f}", ha='center', va='center', fontsize=9.5,
            color=BLUE if r['hit_le_6pct'] else MULBERRY, weight='bold' if not r['hit_le_6pct'] else 'normal')
    fig.text(.035, .045, 'Criterion: error ≤6% of held-out modeled energy · 11 of 12 months meet it', fontsize=9.5)
    export(fig, 'forecast-monthly-holdout')

def residual_interval():
    d = DATA['interval_example']
    fig = figure('Residual spread and explicit uncertainty inputs')
    fig.text(.045, .835, 'Worked inputs: F = 100 kW', fontsize=10.5, weight='bold')
    sample = axes(fig, [.10, .565, .34, .165], ygrid=False)
    sample.spines[['top','right','left']].set_visible(False)
    sample.scatter(d['errors_kw'], [0] * len(d['errors_kw']), s=30, color=BLUE, zorder=3)
    sample.axhline(0, color=RULE, lw=.8)
    sample.set(xlim=(-25,25), ylim=(-1,1), xticks=d['errors_kw'], yticks=[], xlabel='Five residuals (kW)')
    fig.text(.045, .385, f"Sample SD s = {d['sample_std_kw']:.3f} kW", fontsize=9.5)
    fig.text(.045, .295, 'b = clip(1.5s/100, .05, .50) = .23717', fontsize=9.5)
    fig.text(.045, .205, 'Drift 0.4 · observational 0.2', fontsize=9.5)
    fig.text(.045, .115, 'u = 0.05(0.4 + 0.2) = 0.03', fontsize=9.5)
    band = axes(fig, [.595, .26, .365, .49], ygrid=False)
    band.spines[['top','right','left']].set_visible(False)
    band.set(xlim=(55,145), ylim=(0,3), yticks=[], xticks=[60,100,140], xlabel='Nominal power interval (kW)')
    band.axvline(100, color=RULE, lw=.7, linestyle=(0,(2,3)))
    fig.text(.595, .835, 'P10 / P50 / P90', fontsize=10.5, weight='bold')
    for key, y, label, color in [('without_factors',2.15,'Residuals only',BLUE),('with_factors',.85,'With factor inputs',MULBERRY)]:
        vals=d[key]
        band.text(55,y+.56,label,fontsize=9.5,color=color,va='bottom')
        band.plot([vals['p10'], vals['p90']], [y,y], lw=2.2, color=color)
        band.vlines([vals['p10'],vals['p90']],y-.10,y+.10,color=color,lw=1)
        band.scatter([vals['p50']],[y],s=28,color=color,zorder=4)
        for fld in ('p10','p50','p90'):
            value=vals[fld]
            band.text(value,y+.16,f'{value:.2f}' if fld != 'p50' else '100',ha='center',va='bottom',fontsize=9.5,color=color)
    fig.text(.045, .025, 'P10 = max(0, F − 1.28F(b + u))       P90 = F + 1.28F(b + u)', fontsize=9.5)
    export(fig, 'forecast-residual-interval')

def fourier_diagnostic():
    d = next(x for x in SPECTRAL['examples'] if x['site_id'] == 'solar_albuquerque_1')
    fig = figure('A one-week archive resolves daily solar structure')
    fig.text(.035, .85, 'Albuquerque · 25–31 December 2025 · 50 MW modeled solar', fontsize=9.5)
    series = axes(fig, [.085, .255, .47, .47])
    series.plot(np.arange(len(d['rows'])), [r['mw'] for r in d['rows']], color=BLUE, lw=1.25)
    series.set(xlim=(0,167), xticks=[0,48,96,144], xlabel='Hours from 25 December, 00:00 UTC', ylabel='Modeled power (MW)')
    series.yaxis.set_major_locator(MaxNLocator(3))
    ranked = axes(fig, [.70, .255, .26, .47], ygrid=False)
    ranked.spines[['top','right','left']].set_visible(False)
    top=d['top_five']
    y=np.arange(len(top))[::-1]
    colors=[BLUE,MULBERRY,COPPER,COPPER,COPPER]
    ranked.barh(y,[v['amp'] for v in top],height=.56,color=colors)
    ranked.set(yticks=y, yticklabels=[f"{v['period']:g} h" for v in top], xlim=(0,4.75), xticks=[0,2,4], xlabel='|DFT| / N (MW)')
    ranked.tick_params(axis='y',length=0,pad=7)
    for yi,v,c in zip(y,top,colors):
        ranked.text(v['amp']+.10,yi,f"{v['amp']:.3f}",va='center',fontsize=9.5,color=c)
    fig.text(.67, .77, 'Five strongest periods', fontsize=10.5)
    fig.text(.035, .055, '168 hourly samples · DC term omitted · Fourier values are diagnostic magnitudes', fontsize=9.5)
    export(fig, 'forecast-fourier-diagnostic')

physical_curves()
monthly_holdout()
residual_interval()
fourier_diagnostic()
