# Widmo EDS symulantu regolitu LHS-1 przy U_T = 10 kV (plik S11_10kV.mca).
# Uruchomienie: python3 -I widmo_regolit.py <katalog widma-eds>
# Wyjście: widmo_regolit_10kV.pdf/png. Skala energii jak dla pomiarów 13.11 (widma_mca.py).
import sys, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker as tk
BASE = sys.argv[1] if len(sys.argv) > 1 else '.'
L = open(os.path.join(BASE, 'dane_mca/regolit_LHS-1/S11_10kV.mca'), encoding='latin-1').read().splitlines()
i = L.index('8192'); y = np.array([float(x) for x in L[i+1:i+8193]])
lt = float([l for l in L if l.startswith('Live Time')][0].split('=')[1].split()[0])
E = np.arange(8192)*80/8192*1.02156 - 0.0184
r = y/lt
plt.rcParams.update({'font.family': ['TeX Gyre Heros', 'DejaVu Sans'], 'mathtext.fontset': 'custom', 'mathtext.rm': 'TeX Gyre Heros',
                     'mathtext.it': 'TeX Gyre Heros:italic', 'mathtext.bf': 'TeX Gyre Heros:bold', 'pdf.fonttype': 42})
C, R, GR = '#1f4e9c', '#c0392b', '#888888'
fig, ax = plt.subplots(figsize=(6.3, 3.4))
ax.fill_between(E, np.where(r > 0, r, np.nan), 1e-3, color=C, alpha=0.10, lw=0)
ax.semilogy(E, np.where(r > 0, r, np.nan), color=C, lw=0.9)
ax.axvspan(0.3, 0.65, color=GR, alpha=0.18, lw=0); ax.axvline(0.525, color=R, ls='--', lw=0.9)
LAB = [(1.041,'Na',-6,4),(1.254,'Mg',0,4),(1.487,'Al',0,4),(1.740,'Si K$\\alpha$',10,4),(3.313,'K',-4,4),
       (3.691,'Ca K$\\alpha$',0,4),(4.013,'Ca K$\\beta$',6,4),(4.511,'Ti',0,4),(6.404,'Fe K$\\alpha$',0,4),(7.058,'Fe K$\\beta$',4,4)]
for e, t, dx, dy in LAB:
    k = np.argmin(abs(E-e)); yy = r[k-4:k+5].max()
    ax.annotate(t, (e, yy), xytext=(dx, dy), textcoords='offset points', ha='center', va='bottom', fontsize=8)
ax.set_xlim(0.3, 10); ax.set_ylim(0.05, 2e4)
ax.yaxis.set_major_formatter(tk.FuncFormatter(lambda v, p: f'$10^{{{int(round(np.log10(v)))}}}$' if v > 0 else ''))
ax.xaxis.set_major_formatter(tk.FuncFormatter(lambda v, p: f'{v:g}'.replace('.', ',')))
ax.set_xticks([0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
ax.set_xlabel('Energia fotonu $E$ [keV]', fontsize=10); ax.set_ylabel('zliczenia [s$^{-1}$ kanał$^{-1}$]', fontsize=9)
ax.tick_params(labelsize=9); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(os.path.join(BASE, 'widmo_regolit_10kV.pdf')); fig.savefig(os.path.join(BASE, 'widmo_regolit_10kV.png'), dpi=200)
