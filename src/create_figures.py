"""Reproduce the manuscript's PNG figures from the stated analytic equations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Arc, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures' / 'generated'
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({
    'font.family': 'serif', 'font.serif': ['DejaVu Serif'],
    'mathtext.fontset': 'cm', 'font.size': 10,
    'axes.labelsize': 11, 'axes.spines.top': False,
    'axes.spines.right': False, 'axes.linewidth': .7,
    'xtick.direction': 'out', 'ytick.direction': 'out',
    'savefig.bbox': 'tight', 'savefig.dpi': 300,
})


def panel_labels(axes):
    """Keep panel letters outside the plotting and legend regions."""
    for axis, letter in zip(axes, ['(a)', '(b)']):
        axis.set_title(letter, loc='left', pad=8, fontsize=10)


# Introductory Riemannian reference: the same round two-sphere at three
# Ricci-flow parameters.  In dimension two the round radius satisfies
# r(lambda)^2=r(0)^2-2*lambda.  The drawing is a Euclidean embedding aid,
# not an identification of a Lorentzian warp geometry with a sphere.
fig, axis = plt.subplots(figsize=(7.1, 2.55), constrained_layout=True)
axis.set_aspect('equal')
axis.set_xlim(-1.25, 7.6)
axis.set_ylim(-1.45, 1.55)
axis.axis('off')
centres = [0., 3.2, 6.4]
parameters = [0., .15, .30]
radii = np.sqrt(1-2*np.array(parameters))
for centre, radius, label in zip(centres, radii,
                                  [r'$\lambda=0$', r'$\lambda=\lambda_1$', r'$\lambda=\lambda_2$']):
    axis.add_patch(Circle((centre, 0), radius, fill=False, lw=1.25, color='black'))
    # Projected great circles, with hidden half of the equator dashed.
    axis.add_patch(Ellipse((centre, 0), .60*radius, 2*radius,
                           fill=False, lw=.65, color='.35'))
    axis.add_patch(Arc((centre, 0), 2*radius, .50*radius,
                       theta1=0, theta2=180, lw=.65, ls='--', color='.35'))
    axis.add_patch(Arc((centre, 0), 2*radius, .50*radius,
                       theta1=180, theta2=360, lw=.75, color='black'))
    axis.text(centre, -1.29, label, ha='center', va='top', fontsize=11)
for left, right, left_r, right_r in zip(centres[:-1], centres[1:], radii[:-1], radii[1:]):
    axis.add_patch(FancyArrowPatch((left+left_r+.28, .05),
                                   (right-right_r-.28, .05),
                                   arrowstyle='-|>', mutation_scale=11,
                                   lw=.9, color='black'))
axis.text(3.2, 1.40, 'Riemannian reference: a round two-sphere',
          ha='center', va='center', fontsize=11)
fig.savefig(OUT / 'ricci_flow_intuition.png', dpi=300)
plt.close(fig)

# Smooth Burgers data and their characteristic representation.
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
fig.savefig(OUT / 'characteristics.png', dpi=300)
plt.close(fig)

# Exact nonstationary conformal flow.
eta = np.linspace(0, .96, 500)
fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.8), constrained_layout=True)
axs[0].plot(eta, 1-eta, color='black', lw=1.5)
axs[0].set(xlim=(0,1), ylim=(0,1.05), xlabel=r'$\eta=2a^2\lambda$', ylabel=r'$\chi(\lambda)$')
axs[1].plot(eta, 1/(1-eta), color='black', lw=1.5)
axs[1].set(xlim=(0,1), ylim=(0,26), xlabel=r'$\eta=2a^2\lambda$', ylabel=r'$R(\lambda)/R(0)$')
panel_labels(axs)
for axis in axs:
    axis.axvline(1, color='.4', ls='--', lw=.8)
fig.savefig(OUT / 'conformal_flow.png', dpi=300)
plt.close(fig)

# Prescribed rigid wall: nonzero Q differs from vacuum evolution.
zeta = np.linspace(-2, 2, 2400)
sigma, radius, vs = 8.0, 1.0, 1.0
plus, minus = sigma*(zeta+radius), sigma*(zeta-radius)
sechp, sechm = 1/np.cosh(plus)**2, 1/np.cosh(minus)**2
normal = 2*np.tanh(sigma*radius)
beta = vs*(np.tanh(plus)-np.tanh(minus))/normal
bx = vs*sigma*(sechp-sechm)/normal
bxx = vs*(-2*sigma**2*sechp*np.tanh(plus)
           +2*sigma**2*sechm*np.tanh(minus))/normal
Q = bx**2+(beta-vs)*bxx
fig, axs = plt.subplots(1,2,figsize=(7.1,2.7),constrained_layout=True)
axs[0].plot(zeta,beta,color='black',lw=1.4)
axs[0].set(xlim=(-2,2),ylim=(-.04,1.08),xlabel=r'$X_{\rm c}/R_{\rm b}$',ylabel=r'$\beta/v_s$')
axs[1].plot(zeta,Q,color='black',lw=1.2)
axs[1].axhline(0,color='.5',lw=.6)
axs[1].set(xlim=(-2,2),xlabel=r'$X_{\rm c}/R_{\rm b}$',ylabel=r'$Q R_{\rm b}^2$')
panel_labels(axs)
fig.savefig(OUT/'rigid_wall.png', dpi=300)
plt.close(fig)
print(f'Created 4 PNG figures in {OUT}')
