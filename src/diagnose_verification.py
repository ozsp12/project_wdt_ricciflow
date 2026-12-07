"""Supplementary diagnostics; leaves all supplied scripts unchanged.

Run slab_flow.py first, then run this script. It reads slab_flow.json and reruns
asym.py on its wider domain; the original printed prediction is deliberately
retained, followed by comparison with Eq. (decay)'s correct coefficient.
"""
from pathlib import Path
import json
import runpy
import numpy as np

root = Path(__file__).resolve().parent
repository = root.parent
results = repository / 'assets' / 'test_results'
results.mkdir(parents=True, exist_ok=True)
D = json.loads((repository / 'assets' / 'data' / 'slab_flow.json').read_text())
a, b = D['sub'], D['sup']
M = a['mass'][0]
Ninf = 1 - a['vs'] ** 2
mass = np.array(a['mass'])
lam = np.array(a['lam'])
rmax = np.array(a['Rmax'])
blam = np.array(b['lam'])
bmass = np.array(b['mass'])
bprediction = b['truncated_mass'] - 4 * b['kappa'] * blam
summary = {
    'sub_mass': M,
    'sub_mass_drift_abs': float(np.max(np.abs(mass - M))),
    'sub_mass_drift_rel': float(np.max(np.abs(mass - M)) / M),
    'sub_R0_relative_error': a['R0_check'],
    'sub_W_min': a['Wmin'],
    'sub_W_max': a['Wmax'],
    'sup_horizon': b['Xp'],
    'sup_kappa': b['kappa'],
    'sup_lambda_star': b['lam_star'],
    'sup_Lh': b['M0'],
    'sup_truncated_initial_mass': b['truncated_mass'],
    'sup_truncation_relative_error': (b['truncated_mass'] - b['M0']) / b['M0'],
    'sup_masslaw_max_residual': float(np.max(np.abs(bmass - bprediction))),
    'sub_asymptotic_ratios': [],
}
for target in [1, 10, 100, 1000]:
    k = int(np.argmin(np.abs(lam - target)))
    prediction = M / (4 * np.sqrt(np.pi * Ninf)) * lam[k] ** -1.5
    summary['sub_asymptotic_ratios'].append({
        'lam': float(lam[k]), 'ratio': float(rmax[k] / prediction)})
(results / 'numerical_metrics.json').write_text(json.dumps(summary, indent=2))
print('FINITE-DOMAIN METRICS')
print(json.dumps(summary, indent=2))
print('ORIGINAL asym.py OUTPUT (its prediction has a factor Ninf error)')
ns = runpy.run_path(str(root / 'asym.py'))
rho, sol, h = ns['rho'], ns['s'], ns['h']
rows = []
for k in range(1, len(ns['lam'])):
    flow_parameter = float(ns['lam'][k])
    R = ns['curvature'](sol.y[:, k], h)
    prediction = ns['M'] / (4 * np.sqrt(np.pi * ns['Ninf'])) * flow_parameter ** -1.5
    rows.append({
        'lam': flow_parameter,
        'R_centre': float(R[len(R) // 2]),
        'R_max': float(np.max(np.abs(R[5:-5]))),
        'predicted_correct': float(prediction),
        'ratio_correct': float(R[len(R) // 2] / prediction),
    })
wide = {'M': ns['M'], 'Ninf': ns['Ninf'], 'rows': rows}
(results / 'wide_asym_metrics.json').write_text(json.dumps(wide, indent=2))
print('COMPARISON WITH THE UNCHANGED MANUSCRIPT Eq. (decay)')
print(json.dumps(wide, indent=2))
