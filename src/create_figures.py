"""Figures 1 and 2. Characteristics and the prescribed rigid wall."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from figure_checks import FigureChecks, save


def panel_labels(axes):
    """Keep panel letters outside the plotting and legend regions."""
    for axis, letter in zip(axes, ['(a)', '(b)']):
        axis.set_title(letter, loc='left', pad=8, fontsize=10)


def characteristics(checks):
    """Gaussian Burgers data and their characteristic representation."""
    amplitude = .8
    tc = 1 / (amplitude * np.sqrt(2) * np.exp(-.5))
    xi = np.linspace(-3.0, 3.0, 1800)
    b0 = amplitude * np.exp(-xi**2)
    fig, axs = plt.subplots(1, 2, figsize=(7.1, 3.15), constrained_layout=True)
    for ratio, style in [(0, '-'), (.4, '--'), (.8, ':')]:
        axs[0].plot(xi + ratio * tc * b0, b0, color='black', ls=style,
                    lw=1.3, label=fr'$t/t_c={ratio:g}$')
    axs[0].set(xlim=(-2.4, 3.0), ylim=(-.025, .88), xlabel='$x$', ylabel=r'$\beta(t,x)$')
    axs[0].legend(frameon=False, fontsize=9, loc='upper left',
                  bbox_to_anchor=(.015, .985), borderaxespad=0)
    tau = np.linspace(0, 1.17, 300)
    for label in np.linspace(-2.2, 2.2, 31):
        path = label + tau * tc * amplitude * np.exp(-label**2)
        before = tau <= 1
        axs[1].plot(path[before], tau[before], color='black', lw=.55)
        axs[1].plot(path[~before], tau[~before], color='.6', ls=':', lw=.65)
    axs[1].axhline(1, color='black', lw=.9, ls='--')
    axs[1].set(xlim=(-2.3, 3.1), ylim=(0, 1.17), xlabel='$x$', ylabel=r'$t/t_c$')
    panel_labels(axs)
    save(fig, 'characteristics')
    checks.check('characteristics', 'a', 'initial_amplitude',
                 np.max(axs[0].lines[0].get_ydata() * np.exp(xi**2)), .8)
    checks.check('characteristics', 'a', 'profile_count', len(axs[0].lines), 3, 'count')
    # At the minimum of beta_0', the first characteristic Jacobian vanishes.
    xi_min = 1 / np.sqrt(2)
    slope_min = -2 * xi_min * amplitude * np.exp(-xi_min**2)
    checks.check('characteristics', 'b', 'caustic_time', tc, -1 / slope_min,
                 'reference length')
    plt.close(fig)


def rigid_wall(checks):
    """Rigid translate and its longitudinal curvature quantity Q."""
    zeta = np.linspace(-2, 2, 2400)
    sigma, radius, vs = 8.0, 1.0, 1.0
    plus, minus = sigma*(zeta+radius), sigma*(zeta-radius)
    sechp, sechm = 1/np.cosh(plus)**2, 1/np.cosh(minus)**2
    normal = 2*np.tanh(sigma*radius)
    beta = vs*(np.tanh(plus)-np.tanh(minus))/normal
    bx = vs*sigma*(sechp-sechm)/normal
    bxx = vs*(-2*sigma**2*sechp*np.tanh(plus)
              +2*sigma**2*sechm*np.tanh(minus))/normal
    q = bx**2+(beta-vs)*bxx
    fig, axs = plt.subplots(1, 2, figsize=(7.1, 2.7), constrained_layout=True)
    axs[0].plot(zeta, beta / vs, color='black', lw=1.4)
    axs[0].set(xlim=(-2, 2), ylim=(-.04, 1.08), xlabel=r'$X_{\rm c}/R_{\rm b}$',
               ylabel=r'$\beta/v_s$')
    axs[1].plot(zeta, q * radius**2, color='black', lw=1.2)
    axs[1].axhline(0, color='.5', lw=.6)
    axs[1].set(xlim=(-2, 2), xlabel=r'$X_{\rm c}/R_{\rm b}$',
               ylabel=r'$Q R_{\rm b}^2$')
    panel_labels(axs)
    save(fig, 'rigid_wall')
    checks.check('rigid_wall', 'a', 'radius', radius, 1, 'reference length')
    checks.check('rigid_wall', 'a', 'speed', vs, 1)
    checks.check('rigid_wall', 'a', 'sigma_Rb', sigma*radius, 8)
    checks.check('rigid_wall', 'b', 'reflection_error',
                 np.max(np.abs(q-q[::-1])) * radius**2, 0)
    plt.close(fig)


def main():
    plt.rcParams.update({
        'font.family': 'serif', 'font.serif': ['DejaVu Serif'],
        'mathtext.fontset': 'cm', 'font.size': 10,
        'axes.labelsize': 11, 'axes.spines.top': False,
        'axes.spines.right': False, 'axes.linewidth': .7,
        'xtick.direction': 'out', 'ytick.direction': 'out',
        'savefig.bbox': 'tight', 'savefig.dpi': 300,
    })
    checks = FigureChecks('analytic_figures.csv')
    characteristics(checks)
    rigid_wall(checks)
    checks.finish()


if __name__ == '__main__':
    main()
