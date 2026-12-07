import json, numpy as np, matplotlib
from pathlib import Path
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 10})
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'figures' / 'generated'
OUT.mkdir(parents=True, exist_ok=True)
D = json.loads((ROOT / 'assets' / 'data' / 'slab_flow.json').read_text())
a, b = D['sub'], D['sup']
rho = np.array(a['rho']); lam = np.array(a['lam']); W = np.array(a['W']); Rp = np.array(a['R_profiles'])
fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.1))
picks = [0.0, 0.01, 0.1, 1.0, 10.0]
for p in picks:
    k = int(np.argmin(np.abs(lam - p)))
    ax[0].plot(rho, W[k], lw=1.1, label=r'$\lambda=%g$' % p if p else r'$\lambda=0$')
    ax[1].plot(rho, Rp[k], lw=1.1)
ax[0].axhline(1 - a['vs']**2, color='k', ls=':', lw=0.8)
ax[0].set_xlim(-6, 6); ax[0].set_xlabel(r'$X_*/R_b$'); ax[0].set_ylabel(r'$\mathcal{N}$'); ax[0].set_title('(a)', loc='left')
ax[0].legend(fontsize=7.5, frameon=False)
ax[1].set_xlim(-3, 3); ax[1].set_xlabel(r'$X_*/R_b$'); ax[1].set_ylabel(r'$R\,R_b^2$'); ax[1].set_title('(b)', loc='left')
m = (lam > 0) & (lam <= 100)
ax[2].loglog(lam[m], np.array(a['Rmax'])[m], 'k-', lw=1.2, label='numerical')
ref = lam[m][lam[m] > 1]
Ninf = 1 - a['vs']**2
ax[2].loglog(ref, a['mass'][0] / (4*np.sqrt(np.pi*Ninf)) * ref**-1.5, 'k--', lw=0.8, label=r'$M/(4\sqrt{\pi\mathcal{N}_\infty})\,\lambda^{-3/2}$')
ax[2].set_xlabel(r'$\lambda/R_b^2$'); ax[2].set_ylabel(r'$\max|R|\,R_b^2$'); ax[2].set_title('(c)', loc='left')
ax[2].legend(fontsize=7.5, frameon=False)
fig.tight_layout(); fig.savefig(OUT / 'fig_subluminal_flow.pdf'); fig.savefig(OUT / 'fig_subluminal_flow.png', dpi=160)

rho = np.array(b['rho']); lam = np.array(b['lam']); W = np.array(b['W'])
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.1))
for k in [0, 15, 30, 45, 59]:
    ax[0].plot(rho, W[k], lw=1.1, label=r'$\lambda/\lambda_\star=%.2f$' % (lam[k] / b['lam_star']))
ax[0].set_xlabel(r'$X_*/R_b$'); ax[0].set_ylabel(r'$\mathcal{N}$'); ax[0].set_title('(a)', loc='left')
ax[0].set_xlim(-1.5, 1.5); ax[0].set_ylim(-0.05, 1.55)
ax[0].legend(fontsize=7.5, frameon=False, ncol=2, loc='upper center')
ax[1].plot(lam / b['lam_star'], np.array(b['mass']), 'ko', ms=3, label='numerical')
ax[1].plot(lam / b['lam_star'], b['truncated_mass'] - 4 * b['kappa'] * lam, 'k--', lw=0.8, label=r'$L_h-2(\kappa_-+\kappa_+)\lambda$')
ax[1].set_xlabel(r'$\lambda/\lambda_\star$'); ax[1].set_ylabel(r'$\int\mathcal{N}\,dX_*\ /R_b$'); ax[1].set_title('(b)', loc='left')
ax[1].legend(fontsize=7.5, frameon=False)
fig.tight_layout(); fig.savefig(OUT / 'fig_superluminal_interior.pdf'); fig.savefig(OUT / 'fig_superluminal_interior.png', dpi=160)
