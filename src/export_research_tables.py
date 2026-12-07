#!/usr/bin/env python3
"""Export auditable CSV datasets and input-ready LaTeX tables from saved results.

Run from the repository root with ``python src/export_research_tables.py``.
This module uses the standard library only and never evaluates symbolic strings.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
from typing import Any


COVERAGE_FIELDS = ['label', 'number', 'page', 'section', 'role', 'status', 'checks', 'note']
SOURCE = 'calculations/tensor_results.json'
NUMERICAL_SOURCE = 'calculations/validation/numerical_metrics.json'
WIDE_SOURCE = 'calculations/validation/wide_asym_metrics.json'


def _write_csv(path: Path, fields: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def _escape(value: Any) -> str:
    replacements = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%',
                    '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{',
                    '}': r'\}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(replacements.get(character, character) for character in str(value))


def _number(value: Any) -> str:
    if value == '' or value is None:
        return r'\textemdash'
    if not isinstance(value, (int, float)):
        return _escape(value)
    text = format(value, '.9g')
    if 'e' in text:
        mantissa, exponent = text.split('e')
        return r'\(' + mantissa + r'\times 10^{' + str(int(exponent)) + r'}\)'
    return r'\(' + text + r'\)'


def _longtable(path: Path, caption: str, label: str, columns: str,
               headers: list[str], rows: list[list[str]], note: str) -> None:
    header = ' & '.join(headers) + r' \\'
    lines = [r'\begingroup', r'\small', r'\setlength{\tabcolsep}{4pt}',
             r'\renewcommand{\arraystretch}{1.12}', r'\setlength{\LTleft}{0pt}',
             r'\setlength{\LTright}{0pt plus 1fill}', r'\begin{longtable}{' + columns + '}',
             r'\caption{' + caption + r'}\label{' + label + r'}\\',
             r'\toprule', header, r'\midrule', r'\endfirsthead',
             r'\multicolumn{' + str(len(headers)) + r'}{l}{\small\itshape Continued from the previous page}\\',
             r'\toprule', header, r'\midrule', r'\endhead',
             r'\midrule', r'\multicolumn{' + str(len(headers)) + r'}{r}{\small\itshape Continued on the next page}\\',
             r'\endfoot', r'\bottomrule', r'\endlastfoot']
    lines.extend(' & '.join(row) + r' \\' for row in rows)
    lines.extend([r'\end{longtable}', r'\noindent\footnotesize ' + note,
                  r'\par\endgroup', ''])
    path.write_text('\n'.join(lines), encoding='utf-8')


def _indices(value: Any) -> str:
    if value is None:
        return ''
    if isinstance(value, (list, tuple)):
        return ','.join(str(index) for index in value)
    return str(value)


def _table_leaves(value: Any, keys: tuple[str, ...] = ()):
    """Yield saved expression leaves without parsing or evaluating their contents."""
    if isinstance(value, dict) and 'expression' in value:
        yield keys, value
    elif isinstance(value, dict):
        for key, child in value.items():
            yield from _table_leaves(child, keys + (str(key),))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _table_leaves(child, keys + (str(index),))
    else:
        raise ValueError('Malformed component-table leaf at ' + '/'.join(keys))


def _validated_records(packet: dict[str, Any]) -> list[dict[str, Any]]:
    records = packet['records']
    identifiers = [record['id'] for record in records]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError('Duplicate calculation-group identifiers.')
    for record in records:
        residuals = record['residuals']
        if record['scalar_residuals'] != len(residuals):
            raise ValueError('Residual count mismatch in ' + record['id'])
        if any(not isinstance(item.get('zero'), bool) for item in residuals.values()):
            raise ValueError('Residual zero flags must be Boolean in ' + record['id'])
        if any(value['zero'] and value['expression'] != '0' for value in residuals.values()):
            raise ValueError('Zero flag disagrees with the saved residual expression in ' + record['id'])
        failed = [name for name, value in residuals.items() if value['zero'] is not True]
        if set(record['failed_residuals']) != set(failed):
            raise ValueError('Inconsistent failed-residual list in ' + record['id'])
        expected = 'FAIL' if failed else 'PASS'
        if record['status'] != expected:
            raise ValueError('Inconsistent calculation status in ' + record['id'])
        if failed:
            raise ValueError('Cannot export a passing result from failed group ' + record['id'])
    if any(row['status'] == 'MISSING' for row in packet['coverage']):
        raise ValueError('Cannot export an unmapped tensor calculation.')
    return records


def export_tables(packet: dict[str, Any], root: str | Path) -> dict[str, int]:
    """Write tables and flattened data; return actual row counts for every CSV.

    Exact identities are exported from ``packet``. Numerical comparisons come
    exclusively from the two archived JSON records; no numerical solver runs.
    """
    root = Path(root)
    records = _validated_records(packet)
    table_dir, data_dir = root / 'tables', root / 'data'
    table_dir.mkdir(parents=True, exist_ok=True)
    data_dir.mkdir(parents=True, exist_ok=True)
    summary_rows, component_rows, residual_rows = [], [], []
    for number, record in enumerate(records, start=1):
        code = f'C{number:02d}'
        summary_rows.append({'code': code, 'id': record['id'], 'title': record['title'],
                             'scalar_residuals': len(record['residuals']),
                             'failed_residuals': len(record['failed_residuals']),
                             'status': record['status']})
        for expression in record['expressions']:
            component_rows.append({'code': code, 'group': record['id'],
                                   'representation': 'displayed', 'field': expression['name'],
                                   'indices': _indices(expression.get('index')),
                                   'expression': expression['expression'],
                                   'latex': expression.get('latex', ''), 'source': SOURCE})
        for table, entries in record.get('component_tables', {}).items():
            for indices, expression in _table_leaves(entries):
                component_rows.append({'code': code, 'group': record['id'],
                                       'representation': 'full_table', 'field': table,
                                       'indices': '/'.join(indices),
                                       'expression': expression['expression'],
                                       'latex': expression.get('latex', ''), 'source': SOURCE})
        for name, residual in record['residuals'].items():
            residual_rows.append({'code': code, 'group': record['id'], 'residual': name,
                                  'expression': residual['expression'], 'zero': residual['zero'],
                                  'status': 'PASS' if residual['zero'] else 'FAIL', 'source': SOURCE})

    coverage_rows = [{**row, 'checks': ';'.join(row['checks'])}
                     for row in packet['coverage']]
    counts = Counter(row['status'] for row in packet['coverage'])
    scopes = {
        'EXACT CHECK': 'Label mapped to exact residual checks under its recorded assumptions.',
        'GROUP LABEL': 'Parent label of separately catalogued subequations.',
        'DEFINITION': 'Definition or notation; not an independent theorem.',
        'MODEL LAW': 'Chosen evolution or physical model law; not derived by the tensor check.',
        'DOMAIN/ANALYSIS': 'Domain restriction or analytical assumption; no global PDE proof is claimed.'}
    status_order = ['EXACT CHECK', 'GROUP LABEL', 'DEFINITION', 'MODEL LAW', 'DOMAIN/ANALYSIS']
    coverage_summary = [{'status': status, 'equation_labels': counts[status],
                         'scope': scopes.get(status, 'See the equation-specific scope note.')}
                        for status in status_order if status in counts]
    coverage_summary.extend({'status': status, 'equation_labels': counts[status],
                             'scope': scopes.get(status, 'See the equation-specific scope note.')}
                            for status in sorted(set(counts) - set(status_order)))

    numerical = json.loads((root / NUMERICAL_SOURCE).read_text(encoding='utf-8'))
    wide = json.loads((root / WIDE_SOURCE).read_text(encoding='utf-8'))
    numerical_notes = {
        'sub_mass': ('Subluminal initial excess integral', 'Finite interval [-45,45] with zero boundary flux.'),
        'sub_mass_drift_abs': ('Maximum absolute integral drift', 'Numerical integration tolerance; not round-off conservation.'),
        'sub_mass_drift_rel': ('Maximum relative integral drift', 'Fractional drift, not a percentage.'),
        'sub_R0_relative_error': ('Initial relative curvature error', 'Fractional maximum discrepancy from the high-resolution 2Q comparison.'),
        'sub_W_min': ('Minimum subluminal Killing norm', 'Minimum over the archived finite-domain run.'),
        'sub_W_max': ('Maximum subluminal Killing norm', 'Maximum over the archived finite-domain run.'),
        'sup_horizon': ('Positive superluminal horizon', 'Numerical horizon of the specified stationary seed.'),
        'sup_kappa': ('Superluminal surface gravity', 'Common horizon surface gravity for the specified seed.'),
        'sup_lambda_star': ('Conditional extinction parameter', 'Ricci-flow parameter, not physical time; depends on prescribed horizon fluxes.'),
        'sup_Lh': ('Geometric horizon separation', 'Distance in the seed spatial chart between the two horizons.'),
        'sup_truncated_initial_mass': ('Truncated initial interior integral', 'Finite-grid initial integral; no extension through extinction is computed.'),
        'sup_truncation_relative_error': ('Relative interior truncation error', 'Fractional discrepancy between the finite-grid and geometric initial integrals.'),
        'sup_masslaw_max_residual': ('Maximum conditional mass-law residual', 'Prescribed horizon fluxes; checked only up to 0.97 of the extinction parameter.')}
    numerical_rows = []
    for key, value in numerical.items():
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            if key not in numerical_notes:
                raise ValueError('A new numerical metric requires an explicit interpretation: ' + key)
            title, note = numerical_notes[key]
            numerical_rows.append({'metric': key, 'description': title, 'value': value,
                                   'source': NUMERICAL_SOURCE, 'note': note})
    asymptotic_rows = []
    for row in numerical['sub_asymptotic_ratios']:
        asymptotic_rows.append({'domain': 'finite [-45,45]', 'flow_parameter': row['lam'],
                                'R_centre': '', 'R_max': '', 'predicted_correct': '',
                                'ratio_correct': row['ratio'], 'source': NUMERICAL_SOURCE,
                                'note': 'Ratio to the manuscript prediction. Curvature and prediction values are not stored in this archive; late parameter 1000 is boundary-affected.'})
    for row in wide['rows']:
        asymptotic_rows.append({'domain': 'wide [-380,380]', 'flow_parameter': row['lam'],
                                'R_centre': row['R_centre'], 'R_max': row['R_max'],
                                'predicted_correct': row['predicted_correct'],
                                'ratio_correct': row['ratio_correct'], 'source': WIDE_SOURCE,
                                'note': 'Manuscript heat-linearisation coefficient, not the erroneous prefactor retained in the archived asym.py; numerical evidence is not a nonlinear convergence proof.'})

    datasets = {
        'verification_summary': (table_dir, ['code', 'id', 'title', 'scalar_residuals', 'failed_residuals', 'status'], summary_rows),
        'equation_coverage': (table_dir, COVERAGE_FIELDS, coverage_rows),
        'coverage_summary': (table_dir, ['status', 'equation_labels', 'scope'], coverage_summary),
        'numerical_diagnostics': (table_dir, ['metric', 'description', 'value', 'source', 'note'], numerical_rows),
        'asymptotic_comparison': (table_dir, ['domain', 'flow_parameter', 'R_centre', 'R_max', 'predicted_correct', 'ratio_correct', 'source', 'note'], asymptotic_rows),
        'tensor_components': (data_dir, ['code', 'group', 'representation', 'field', 'indices', 'expression', 'latex', 'source'], component_rows),
        'tensor_residuals': (data_dir, ['code', 'group', 'residual', 'expression', 'zero', 'status', 'source'], residual_rows)}
    for name, (directory, fields, rows) in datasets.items():
        _write_csv(directory / (name + '.csv'), fields, rows)

    _longtable(table_dir / 'verification_summary.tex', 'Exact calculation groups and scalar residual checks.',
               'tab:verification-summary', r'@{}>{\raggedright\arraybackslash}p{0.06\textwidth}>{\raggedright\arraybackslash}p{0.62\textwidth}rrl@{}',
               ['Code', 'Calculation group', 'Checks', 'Failed', 'Status'],
               [[_escape(row['code']), _escape(row['title']), str(row['scalar_residuals']),
                 str(row['failed_residuals']), _escape(row['status'])] for row in summary_rows],
               'Codes identify groups in the component report and CSV datasets. '
               'Checks are scalar residuals, including symmetry-related slots; their count is not a count of independent theorems. '
               r'Source: \path{../calculations/tensor_results.json}.')
    _longtable(table_dir / 'coverage_summary.tex', 'Scope of the manuscript equation-label inventory.',
               'tab:coverage-summary', r'@{}>{\raggedright\arraybackslash}p{0.24\textwidth}r>{\raggedright\arraybackslash}p{0.64\textwidth}@{}',
               ['Status', 'Labels', 'Interpretation'],
               [[_escape(row['status']), str(row['equation_labels']), _escape(row['scope'])]
                for row in coverage_summary],
               'Counts include parent labels and separately labelled subequations. Exact checks inherit their recorded assumptions. '
               'Definitions, model laws and analytical assumptions are distinguished from verified tensor identities; no existence, uniqueness or nonlinear convergence theorem follows from these counts.')
    _longtable(table_dir / 'numerical_diagnostics.tex', 'Archived stationary-wall numerical diagnostics.',
               'tab:numerical-diagnostics', r'@{}>{\raggedright\arraybackslash}p{0.28\textwidth}r>{\raggedright\arraybackslash}p{0.44\textwidth}@{}',
               ['Quantity', 'Value', 'Qualification'],
               [[_escape(row['description']), _number(row['value']), _escape(row['note'])]
                for row in numerical_rows],
               'All relative errors are fractions, not percentages. The archived runs use bubble radius 1 and wall steepness 8, with seed speed 1/2 in the subluminal case and 2 in the superluminal case. Boundary prescriptions and finite-domain qualifications remain those of the archived runs. '
               r'Source: \path{../calculations/validation/numerical_metrics.json}.')
    _longtable(table_dir / 'asymptotic_comparison.tex', 'Finite- and wide-domain decay comparisons.',
               'tab:asymptotic-comparison', r'@{}>{\raggedright\arraybackslash}p{0.18\textwidth}rrrr@{}',
               ['Domain', r'\(\lambda\)', r'\(R(0,\lambda)\)', 'Prediction', 'Ratio'],
               [[_escape(row['domain']), _number(row['flow_parameter']), _number(row['R_centre']),
                 _number(row['predicted_correct']), _number(row['ratio_correct'])]
                for row in asymptotic_rows],
               r'The auxiliary Ricci-flow parameter \(\lambda\) is independent of physical coordinate time. '
               'Dashes denote values absent from the archived finite-domain JSON, not zero values. '
               'The finite-domain ratio at parameter 1000 is affected by the closed boundary. '
               'The wide-domain prediction uses the manuscript heat-linearisation coefficient; numerical agreement does not prove nonlinear convergence. '
               r'Sources: \path{../calculations/validation/numerical_metrics.json} and '
               r'\path{../calculations/validation/wide_asym_metrics.json}.')
    document = r'''\documentclass[10pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[margin=20mm]{geometry}
\usepackage{lmodern,booktabs,longtable,array,needspace}
\usepackage{xcolor,hyperref}
\hypersetup{colorlinks=true,linkcolor=black,urlcolor=blue!45!black}
\title{Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry\\Research Result Tables}
\author{Osvaldo L. Santos-Pereira}
\date{}
\begin{document}
\maketitle
These tables are exported by \path{src/export_research_tables.py} from the saved tensor packet and archived numerical diagnostics. They expose the evaluated calculation groups, equation-label scope and finite-domain numerical comparisons. The scalar residual count does not count independent theorems. Exact symbolic checks do not establish global Lorentzian flow existence, nonlinear convergence or an exterior boundary prescription.
\section{Exact calculation groups}
\input{verification_summary.tex}
\Needspace{14\baselineskip}
\section{Equation coverage}
\input{coverage_summary.tex}
\section{Numerical diagnostics}
\input{numerical_diagnostics.tex}
\Needspace{19\baselineskip}
\section{Asymptotic comparisons}
\input{asymptotic_comparison.tex}
\end{document}
'''
    (table_dir / 'results_tables.tex').write_text(document, encoding='utf-8')
    return {name: len(rows) for name, (_, _, rows) in datasets.items()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1],
                        help='Repository root; defaults to the parent of src/.')
    arguments = parser.parse_args()
    packet = json.loads((arguments.root / SOURCE).read_text(encoding='utf-8'))
    print(json.dumps(export_tables(packet, arguments.root), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
