"""Figure 5. Curvature, decay and horizon loss in the computed solutions."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from figure_checks import FigureChecks, save, solutions
from slab_flow import INTERIOR

INK, ORANGE = '#222222', '#f47230'
RAMP = ['#84b9f3', '#519ced', '#2370cd', '#1757ac', '#0e3d7e']
FIGURE = 'fig_flow_profiles'


def main():
    plt.rcParams.update({
        'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 9,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#555',
        'axes.labelcolor': '#222', 'xtick.color': '#444', 'ytick.color': '#444',
    })
    checks = FigureChecks('profile_samples.csv')
    sub, sup = solutions()
    rho = np.asarray(sub['rho'])
    lam = np.asarray(sub['lam'])
    curvature = np.asarray(sub['R_profiles'])
    maximum = np.asarray(sub['Rmax'])
    mass0 = sub['mass'][0]
    n_inf = 1 - sub['vs']**2
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.6))

    # Select stored times and use the actual coordinates in the legend.
    visible = np.abs(rho) < 3
    requested = (0, .01, .1, 1, 10)
    for i, (colour, target) in enumerate(zip(RAMP, requested, strict=True)):
        k = np.argmin(np.abs(lam-target))
        checks.check(FIGURE, 'a', f'lambda_over_Rb2_{i}', lam[k], target)
        ax[0].plot(rho[visible], curvature[k, visible], color=colour, lw=1.3,
                   label=fr'${lam[k]:g}$')
    checks.check(FIGURE, 'a', 'profile_count', len(ax[0].lines), len(requested), 'count')
    checks.check(FIGURE, 'a', 'speed', sub['vs'], .5)
    ax[0].axhline(0, color='#bbb', lw=.7)
    ax[0].set(xlabel=r'$X_*/R_b$', ylabel=r'$R\,R_b^2$', ylim=(-9, 15))
    ax[0].legend(title=r'$\lambda/R_b^2$', fontsize=7, title_fontsize=7,
                 frameon=False, loc='upper left', bbox_to_anchor=(0, 1),
                 ncol=1, handlelength=1.2)
    ax[0].set_title('(a) subluminal curvature', fontsize=9, loc='left', color=INK)

    # Use the same edge-cell exclusion as the solver's curvature stencil.
    shown = (lam > 0) & (lam <= 100)
    measured = np.max(np.abs(curvature[shown][:, INTERIOR]), axis=1)
    checks.check(FIGURE, 'b', 'max_profile_discrepancy',
                 np.max(np.abs(measured-maximum[shown])), 0)
    ax[1].loglog(lam[shown], maximum[shown], color=RAMP[3], lw=1.6, label='numerical')
    times = np.logspace(0, 2, 50)
    guide = mass0/(4*np.sqrt(np.pi*n_inf))*times**(-1.5)
    checks.check(FIGURE, 'b', 'linear_coefficient', guide[0],
                 mass0 / np.sqrt(16*np.pi*n_inf))
    ax[1].loglog(times, guide, color=ORANGE, lw=1.2, ls=(0, (4, 2)),
                 label=r'$\mathcal{M}\lambda^{-3/2}/(4\sqrt{\pi\mathcal{N}_\infty})$')
    # Match the labelled decades in the supplied plot across Matplotlib versions.
    ax[1].set_xticks([1e-4, 1e-2, 1, 1e2])
    ax[1].set(xlabel=r'$\lambda/R_b^2$', ylabel=r'$\max|R|\,R_b^2$')
    ax[1].legend(fontsize=7, frameon=False, loc='lower left')
    ax[1].set_title('(b) curvature decay', fontsize=9, loc='left', color=INK)

    # Retain the last point even when a stride of two would omit it.
    scaled = np.asarray(sup['lam']) / sup['lam_star']
    integral = np.asarray(sup['mass'])
    shown = np.union1d(np.arange(0, len(scaled), 2), [len(scaled)-1])
    ax[2].plot(scaled[shown], integral[shown], 'o', ms=2.6, color=RAMP[3], label='numerical')
    x = np.linspace(0, 1, 50)
    law = sup['M0']*(1-x)
    ax[2].plot(x, law, color=ORANGE, lw=1.2, ls=(0, (4, 2)),
               label=r'$L_h-2(\kappa_-+\kappa_+)\lambda$')
    checks.check(FIGURE, 'c', 'last_lambda_over_lambda_star', scaled[shown[-1]], .97)
    checks.check(FIGURE, 'c', 'initial_linear_law', law[0], 2*sup['Xp'], 'R_b')
    checks.check(FIGURE, 'c', 'exhausted_linear_law', law[-1],
                 sup['M0'] - 4*sup['kappa']*sup['lam_star'], 'R_b')
    ax[2].set(xlabel=r'$\lambda/\lambda_\star$',
              ylabel=r'$\int\mathcal{N}\,\mathrm{d}X_*/R_b$')
    ax[2].legend(fontsize=7, frameon=False, loc='upper right')
    ax[2].set_title('(c) superluminal interior', fontsize=9, loc='left', color=INK)
    fig.tight_layout(w_pad=1.2)
    save(fig, FIGURE)
    plt.close(fig)
    checks.finish()


if __name__ == '__main__':
    main()
