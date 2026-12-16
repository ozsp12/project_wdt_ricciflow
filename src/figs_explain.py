"""Render the stationary-wall light cones, Killing norm and flow maps.

Run python src/figs_explain.py from the repository root. The stored results
are read directly from the compressed archive in data/.
"""
import lzma
from pathlib import Path

import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Polygon
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'figures' / 'generated'
OUTPUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,
  'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#555','axes.labelcolor':'#222',
  'xtick.color':'#444','ytick.color':'#444'})
BLUE,ORANGE,INK,GREY='#257de0','#f47230','#222222','#8a8a8a'
Rb,sig=1.0,8.0
def f(r): return (np.tanh(sig*(r+Rb))-np.tanh(sig*(r-Rb)))/(2*np.tanh(sig*Rb))
X=np.linspace(-2.6,2.6,2001)

# ---------- Figure A: light cones and Killing norm ----------
fig,ax=plt.subplots(2,2,figsize=(7.2,5.4),gridspec_kw={'height_ratios':[1.25,1]},sharex=True)
for j,vs in enumerate([0.5,2.0]):
    bc=vs*f(np.abs(X))-vs; N0=1-bc**2
    a=ax[0,j]; h=0.27
    for X0 in np.linspace(-2.2,2.2,9):
        b=vs*f(abs(X0))-vs; timelike=(1-b*b)>1e-9
        for t0 in [0.5]:
            P=[(X0,t0),(X0+(b-1)*h,t0+h),(X0+(b+1)*h,t0+h)]
            c=BLUE if timelike else ORANGE
            a.add_patch(Polygon(P,closed=True,fc=c,ec=c,alpha=0.35,lw=1))
        a.plot([X0,X0],[0.35,0.95],color=GREY,lw=0.8,ls=(0,(2,2)))
    a.set_ylim(0.2,1.05); a.set_yticks([]); a.set_xlim(-2.8,2.8)
    a.set_ylabel('time $t$ (bubble frame)' if j==0 else '')
    a.set_title(['Subluminal wall, $v_s=1/2$','Superluminal wall, $v_s=2$'][j],fontsize=10,color=INK,loc='left')
    a=ax[1,j]
    a.axhline(0,color='#bbb',lw=0.8)
    a.fill_between(X,0,N0,where=N0>=0,color=BLUE,alpha=0.18,lw=0)
    a.fill_between(X,N0,0,where=N0<0,color=ORANGE,alpha=0.18,lw=0)
    a.plot(X,N0,color=INK,lw=1.6)
    a.set_xlabel(r'comoving position $X_c/R_b$')
    if j==0: a.set_ylabel(r'Killing norm $\mathcal{N}_0=1-\beta_c^2$')
    if vs<1:
        a.set_ylim(-0.1,1.15)
        a.annotate(r'clocks keep exterior time, $\sqrt{\mathcal{N}_0}=1$',(0,1),(0,1.08),ha='center',fontsize=8,color=INK)
        a.text(-2.5,0.62,'flow: forward\ndiffusion\neverywhere',fontsize=8,color=BLUE,va='center')
        a.annotate(r'$\mathcal{N}_\infty=1-v_s^2$',(2.0,0.75),(1.25,0.4),fontsize=8,color=INK,arrowprops=dict(arrowstyle='-',color=GREY,lw=0.8))
    else:
        a.set_ylim(-3.4,1.4)
        Xh=X[np.where(np.diff(np.sign(N0)))[0]]
        for xh,lab in zip(Xh,[r'$X_-$',r'$X_+$']):
            for aa in ax[:,j]: aa.axvline(xh,color=INK,lw=0.9)
            ax[0,j].text(xh,0.97,lab,ha='center',fontsize=9,color=INK)
        a.text(0,0.3,'forward\n(timelike)',ha='center',fontsize=8,color=BLUE)
        a.text(-1.95,-2.2,'backward\n(spacelike)',ha='center',fontsize=8,color=ORANGE)
        a.text(1.95,-2.2,'backward\n(spacelike)',ha='center',fontsize=8,color=ORANGE)
fig.tight_layout()
fig.savefig(OUTPUT / 'fig_cones_killing_norm.pdf'); fig.savefig(OUTPUT / 'fig_cones_killing_norm.png',dpi=300)
plt.close(fig)

# ---------- Figure B: the flow as a (position, flow-parameter) map ----------
with lzma.open(ROOT / 'data' / 'slab_flow.json.xz', 'rt', encoding='utf-8') as stream:
    d = json.load(stream)
ramp=['#ffffff','#cce3fd','#9dc8f7','#6aabf1','#338ced','#2370cd','#1757ac','#0e3d7e']
cmap=LinearSegmentedColormap.from_list('b',ramp)
fig,ax=plt.subplots(1,2,figsize=(7.2,3.4))
s=d['sub']; rho=np.array(s['rho']); lam=np.array(s['lam']); W=np.array(s['W'])
m=(rho>-8)&(rho<8); k=(lam>=1e-3)&(lam<=100)
pc=ax[0].pcolormesh(rho[m],lam[k],W[k][:,m],cmap=cmap,vmin=0.75,vmax=1.0,shading='auto',rasterized=True)
ax[0].set_yscale('log'); ax[0].set_xlabel(r'tortoise coordinate $X_*/R_b$'); ax[0].set_ylabel(r'flow parameter $\lambda/R_b^2$')
ax[0].set_title('Subluminal: the bubble disperses',fontsize=9,loc='left',color=INK)
cb=fig.colorbar(pc,ax=ax[0],pad=0.02); cb.set_label(r'$\mathcal{N}$ (clock rate$^2$)'); cb.set_ticks([0.75,0.8,0.9,1.0]); cb.set_ticklabels([r'$0.75=\mathcal{N}_\infty$','0.8','0.9','1'])
s=d['sup']; rho=np.array(s['rho']); lam=np.array(s['lam'])/s['lam_star']; W=np.array(s['W']); kap=s['kappa']
m=(rho>-1.6)&(rho<1.6)
pc=ax[1].pcolormesh(rho[m],lam,W[:,m],cmap=cmap,vmin=0,vmax=1.0,shading='auto',rasterized=True)
ax[1].axhline(1,color=ORANGE,lw=1.2,ls=(0,(4,2)))
ax[1].text(0,1.02,r'$\lambda_\star=L_h/[2(\kappa_-+\kappa_+)]$',ha='center',va='bottom',fontsize=8,color=INK)
ax[1].set_ylim(0,1.12); ax[1].set_xlabel(r'tortoise coordinate $X_*/R_b$'); ax[1].set_ylabel(r'$\lambda/\lambda_\star$')
ax[1].set_title('Superluminal: eaten from the horizons',fontsize=9,loc='left',color=INK)
cb=fig.colorbar(pc,ax=ax[1],pad=0.02); cb.set_label(r'$\mathcal{N}$ between the horizons')
fig.tight_layout(w_pad=2.5); fig.savefig(OUTPUT / 'fig_flow_maps.pdf'); fig.savefig(OUTPUT / 'fig_flow_maps.png',dpi=300)
plt.close(fig)
