"""Figures 3 and 4. Comoving light cones and maps of the Killing norm."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Polygon
import numpy as np

from figure_checks import FigureChecks, save, solutions
from slab_flow import Rb, sigma, f

BLUE, ORANGE, INK, GREY = '#257de0', '#f47230', '#222222', '#8a8a8a'


def light_cones(sub, sup, checks):
    """The two null directions are beta_c ± 1 in comoving coordinates."""
    name = 'fig_cones_killing_norm'
    x = np.linspace(-2.6, 2.6, 2001)
    fig, ax = plt.subplots(2, 2, figsize=(7.2, 4.6),
                           gridspec_kw={'height_ratios': [.8, 1]}, sharex=True)
    checks.check(name, 'both', 'radius', Rb, 1, 'reference length')
    checks.check(name, 'both', 'sigma_Rb', sigma*Rb, 8)
    for j, data in enumerate((sub, sup)):
        vs = data['vs']
        bc = vs*f(np.abs(x))-vs
        n0 = 1-bc**2
        panel = ('subluminal', 'superluminal')[j]
        checks.check(name, panel, 'speed', vs, (.5, 2)[j])
        checks.check(name, panel, 'central_norm', n0[np.argmin(np.abs(x))], 1)
        crossing_count = np.count_nonzero(np.diff(np.signbit(n0)))
        checks.check(name, panel, 'horizons', crossing_count, (0, 2)[j], 'count')
        a = ax[0, j]
        h, t0 = .27, .5
        for x0 in np.linspace(-2.2, 2.2, 9):
            b = vs*f(abs(x0))-vs
            vertices = [(x0, t0), (x0+(b-1)*h, t0+h), (x0+(b+1)*h, t0+h)]
            colour = BLUE if 1-b*b > 0 else ORANGE
            a.add_patch(Polygon(vertices, closed=True, fc=colour, ec=colour, alpha=.35, lw=1))
            a.plot([x0, x0], [.42, .84], color=GREY, lw=.8, ls=(0, (2, 2)))
        a.set(ylim=(.38, .86), yticks=[], xlim=(-2.8, 2.8),
              ylabel='time $t$ (bubble frame)' if j == 0 else '')
        a.set_title(['Subluminal wall, $v_s=1/2$', 'Superluminal wall, $v_s=2$'][j],
                    fontsize=10, color=INK, loc='left')
        a = ax[1, j]
        a.axhline(0, color='#bbb', lw=.8)
        a.fill_between(x, 0, n0, where=n0 >= 0, color=BLUE, alpha=.18, lw=0)
        a.fill_between(x, n0, 0, where=n0 < 0, color=ORANGE, alpha=.18, lw=0)
        a.plot(x, n0, color=INK, lw=1.6)
        a.set_xlabel(r'comoving position $X_c/R_b$')
        if j == 0:
            a.set_ylabel(r'Killing norm $\mathcal{N}_0=1-\beta_c^2$')
            a.set_ylim(-.1, 1.15)
            a.annotate(r'clocks keep exterior time, $\sqrt{\mathcal{N}_0}=1$',
                       (0, 1), (0, 1.08), ha='center', fontsize=8, color=INK)
            a.text(-2.5, .62, 'flow: forward\ndiffusion\neverywhere',
                   fontsize=8, color=BLUE, va='center')
            a.annotate(r'$\mathcal{N}_\infty=1-v_s^2$', (2, .75), (1.25, .4),
                       fontsize=8, color=INK, arrowprops=dict(arrowstyle='-', color=GREY, lw=.8))
        else:
            a.set_ylim(-3.4, 1.4)
            # Centre each line on the root used by the solver, rather than a grid edge.
            for xh, label in [(-sup['Xp'], r'$X_-$'), (sup['Xp'], r'$X_+$')]:
                for axes in ax[:, j]:
                    axes.axvline(xh, color=INK, lw=.9)
                ax[0, j].text(xh+.06, .80, label, ha='left', fontsize=9, color=INK)
            checks.check(name, panel, 'norm_at_horizon',
                         1-(vs*f(sup['Xp'])-vs)**2, 0)
            a.text(0, .3, 'forward\n(timelike)', ha='center', fontsize=8, color=BLUE)
            for xpos in (-1.95, 1.95):
                a.text(xpos, -2.2, 'backward\n(spacelike)', ha='center', fontsize=8, color=ORANGE)
    fig.tight_layout()
    save(fig, name)
    plt.close(fig)


def flow_maps(sub, sup, checks):
    """Map the scalar solution over the two tortoise-coordinate domains."""
    name = 'fig_flow_maps'
    ramp = ['#ffffff', '#cce3fd', '#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac', '#0e3d7e']
    cmap = LinearSegmentedColormap.from_list('b', ramp)
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.4))
    rho, lam, norm = (np.asarray(sub[key]) for key in ('rho', 'lam', 'W'))
    m = (rho > -8) & (rho < 8)
    k = (lam >= 1e-3) & (lam <= 100)
    lower = 1-sub['vs']**2
    pc = ax[0].pcolormesh(rho[m], lam[k], norm[k][:, m], cmap=cmap, vmin=lower, vmax=1,
                          shading='auto', rasterized=True)
    ax[0].set(yscale='log', xlabel=r'tortoise coordinate $X_*/R_b$',
              ylabel=r'flow parameter $\lambda/R_b^2$')
    ax[0].set_title('Subluminal: the bubble disperses', fontsize=9, loc='left', color=INK)
    cb = fig.colorbar(pc, ax=ax[0], pad=.02)
    cb.set_label(r'$\mathcal{N}$ (clock rate$^2$)')
    cb.set_ticks([.75, .8, .9, 1])
    cb.set_ticklabels([r'$0.75=\mathcal{N}_\infty$', '0.8', '0.9', '1'])
    checks.check(name, 'subluminal', 'asymptotic_norm', pc.get_clim()[0], .75)
    checks.check(name, 'subluminal', 'last_lambda_over_Rb2', lam[k][-1], 100)
    rho, lam, norm = (np.asarray(sup[key]) for key in ('rho', 'lam', 'W'))
    scaled = lam / sup['lam_star']
    m = (rho > -1.6) & (rho < 1.6)
    pc = ax[1].pcolormesh(rho[m], scaled, norm[:, m], cmap=cmap, vmin=0, vmax=1,
                          shading='auto', rasterized=True)
    ax[1].axhline(1, color=ORANGE, lw=1.2, ls=(0, (4, 2)))
    ax[1].text(0, 1.02, r'$\lambda_\star=L_h/[2(\kappa_-+\kappa_+)]$',
               ha='center', va='bottom', fontsize=8, color=INK)
    ax[1].set(ylim=(0, 1.12), xlabel=r'tortoise coordinate $X_*/R_b$',
              ylabel=r'$\lambda/\lambda_\star$')
    ax[1].set_title('Superluminal: eaten from the horizons', fontsize=9, loc='left', color=INK)
    cb = fig.colorbar(pc, ax=ax[1], pad=.02)
    cb.set_label(r'$\mathcal{N}$ between the horizons')
    checks.check(name, 'superluminal', 'extinction_parameter',
                 sup['lam_star'], 2*sup['Xp']/(4*sup['kappa']), 'R_b^2')
    checks.check(name, 'superluminal', 'last_lambda_over_lambda_star', scaled[-1], .97)
    fig.tight_layout(w_pad=2.5)
    save(fig, name)
    plt.close(fig)


def main():
    plt.rcParams.update({
        'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 9,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#555',
        'axes.labelcolor': '#222', 'xtick.color': '#444', 'ytick.color': '#444',
    })
    checks = FigureChecks('geometry_maps.csv')
    sub, sup = solutions()
    light_cones(sub, sup, checks)
    flow_maps(sub, sup, checks)
    checks.finish()


if __name__ == '__main__':
    main()
