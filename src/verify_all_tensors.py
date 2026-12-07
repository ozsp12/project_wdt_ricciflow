"""Recompute the manuscript's tensor identities and publish their components.

Run from any working directory:
    python src/verify_all_tensors.py --pdf

Detailed reports belong in calculations/, readable tables in tables/, and
machine-readable component and residual exports in data/. A failed exact residual or an
uncovered tensor-identity label makes the command fail. Analytical theorems and
physical model postulates are explicitly distinguished from algebraic checks.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import re
import shlex
import subprocess
import sys
import time
import unicodedata

import sympy as sp
from sympy.core.function import AppliedUndef
from sympy.printing.latex import LatexPrinter
from tensor_core import simplify, zero

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'calculations'


class ComponentPrinter(LatexPrinter):
    """Suppress repeated field arguments, retaining every derivative index."""
    def _print_Function(self, expr, exp=None):
        if isinstance(expr, AppliedUndef):
            name = super()._print_Symbol(sp.Symbol(expr.func.__name__))
            return name if exp is None else r'\left('+name+r'\right)^{'+str(exp)+'}'
        return super()._print_Function(expr, exp)

    def _print_Derivative(self, expr):
        if isinstance(expr.expr, AppliedUndef):
            indices = ' '.join(self._print(v) for v,n in expr.variable_count for _ in range(n))
            return r'\partial_{'+indices+'} '+self._print(expr.expr)
        return super()._print_Derivative(expr)


PRINTER = ComponentPrinter()


def tex(text):
    replacements = {'β':'beta','λ':'lambda','θ':'theta','χ':'chi','κ':'kappa',
                    'μ':'mu','ρ':'rho','∇':'nabla','∞':'infinity','−':'-',
                    '→':' -> ','×':' x ','–':'--','—':'---','²':'^2'}
    for a,b in replacements.items(): text=str(text).replace(a,b)
    text=unicodedata.normalize('NFKD',str(text)).encode('ascii','ignore').decode()
    table={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$',
           '#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(table.get(c,c) for c in text)


def code_label(text):
    pieces=re.split(r'([:_-])',str(text))
    return r'\texttt{'+''.join(tex(p)+(r'\allowbreak{}' if p in ':_-' else '') for p in pieces)+'}'


def expression_lines(expr):
    if not isinstance(expr,sp.Expr):return [PRINTER.doprint(expr)]
    expanded=sp.expand(expr)
    terms=sp.Add.make_args(expanded)
    lines=[];line='';count=0
    for term in terms:
        part=PRINTER.doprint(term)
        if line or lines:
            if not part.lstrip().startswith('-'):part='+'+part
        if line and (len(line)+len(part)>190 or count>=2):
            lines.append(line);line='';count=0
        line+=part;count+=1
    if line:lines.append(line)
    return lines or ['0']


def expr_packet(expr):
    expr=sp.sympify(expr)
    return {'expression':str(expr),'srepr':sp.srepr(expr),
            'latex':PRINTER.doprint(expr),'latex_lines':expression_lines(expr)}


def fields(name, value):
    if isinstance(value,(list,tuple)):value=sp.Matrix(value)
    if isinstance(value,sp.MatrixBase):
        return [{'name':name,'index':[i,j],**expr_packet(value[i,j])}
                for i in range(value.rows) for j in range(value.cols)]
    return [{'name':name,'index':None,**expr_packet(value)}]


def flatten_residuals(residuals):
    flat={}
    for name,value in residuals.items():
        if isinstance(value,sp.MatrixBase):
            for i in range(value.rows):
                for j in range(value.cols):flat[f'{name}[{i},{j}]']=simplify(value[i,j])
        else:flat[name]=simplify(value)
    return flat


def raw_tables(value):
    if isinstance(value,dict):return {str(k):raw_tables(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [raw_tables(v) for v in value]
    if isinstance(value,sp.MatrixBase):return [[raw_tables(value[i,j]) for j in range(value.cols)] for i in range(value.rows)]
    return {'expression':str(value),'srepr':sp.srepr(sp.sympify(value))}


def pack_record(record):
    residuals=flatten_residuals(record['residuals'])
    failed=[name for name,value in residuals.items() if value!=0]
    result={k:v for k,v in record.items() if k not in ['expressions','residuals','component_tables']}
    result.update(status='FAIL' if failed else 'PASS',scalar_residuals=len(residuals),failed_residuals=failed,
                  expressions=[f for name,v in record['expressions'].items() for f in fields(name,v)],
                  residuals={name:{'expression':str(v),'srepr':sp.srepr(v),'zero':v==0} for name,v in residuals.items()})
    if 'component_tables' in record:result['component_tables']=raw_tables(record['component_tables'])
    return result


MODEL_LAWS={'eq:einstein-field-equation','eq:source_lambda_convention','eq:ricci-flow',
            'eq:normalised-flow','eq:ricci-soliton','eq:ricci-deturck'}
DOMAIN_LABELS={'eq:initial-profile-definition','eq:characteristic-chart-domain','eq:caustic-time'}
DEFINITIONS={'eq:einstein-tensor-definition','eq:initial-lapse','eq:initial-spatial-metric',
             'eq:alcubierre-original-metric','eq:thesis-shift-convention','eq:one-shift','eq:source_metric'}
ALIASES={'eq:source_qQ':'eq:scalar-aux',
         'eq:product-tensor':'eq:product','eq:product-longitudinal':'eq:product',
         'eq:Q-definition':'eq:planar-ricci',
         'eq:planar-ricci-components':'eq:planar-ricci','eq:planar-ricci-scalar':'eq:planar-ricci',
         'eq:two-dimensional-riemann-tensor':'eq:two-dimensional-riemann',
         'eq:two-dimensional-riemann-scalar':'eq:two-dimensional-riemann',
         'eq:initial-Taylor':'eq:vector-initial-flow','eq:vector-fixed-system':'eq:vector-ricci'}


def coverage(spec,records):
    mapping={}
    for r in records:
        for label in r.get('equation_labels',[]):mapping.setdefault(label,[]).append(r['id'])
    rows=[]
    for eq in spec['equations']:
        row=dict(eq);label=eq['label'];ids=mapping.get(label,mapping.get(ALIASES.get(label,''),[]))
        if label in MODEL_LAWS:status='MODEL LAW';note='Postulate/flow definition; related algebra is checked, not the physical law.'
        elif label in DEFINITIONS:status='DEFINITION';note='Metric/sign or initial-field definition implemented by the coordinate calculations.'
        elif label in DOMAIN_LABELS:status='DOMAIN/ANALYSIS';note='Definition or global domain/focusing hypothesis; no CAS proof is claimed.'
        elif ids:status='EXACT CHECK';note='Component/differential identity under the calculation group assumptions.'
        elif eq['group_parent']:
            status='GROUP LABEL';note='Parent of separately catalogued subequations.'
        elif eq['role']=='definition':status='DEFINITION';note='A prescribed profile, coordinate or parameter definition.'
        elif eq['coverage_group']=='flow_definitions':status='DEFINITION/ANALYSIS';note='General construction or analytical principal-part statement.'
        else:status='MISSING';note='No exact certificate has been mapped to this displayed calculation.'
        row.update(status=status,checks=ids,note=note);rows.append(row)
    return rows


NAME_MAP={'metric':'g','inverse_metric':r'g^{-1}','normal':'n','normal_covector':r'n^\flat',
          'spatial_metric':r'(h_{ij})','spatial_projector':r'(h^\mu{}_{\nu})',
          'Gamma_zero_spatial':r'(\Gamma^0{}_{ij})','extrinsic_curvature':r'(K_{ij})',
          'normal_Lie_derivative':r'(\mathcal L_n h)_{ij}'}


def math_name(name,index):
    name=NAME_MAP.get(name,name)
    if re.fullmatch(r'[A-Za-z0-9_ ]+',name):name=r'\operatorname{'+tex(name)+'}'
    if index is not None:name=r'\left['+name+r'\right]_{'+','.join(map(str,index))+'}'
    return name


def render(packet):
    records=packet['records'];rows=packet['coverage']
    codes={r['id']:f'C{i+1:02d}' for i,r in enumerate(records)}
    out=[r'''\documentclass[10pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,amsmath,amssymb,mathtools}
\usepackage[a4paper,margin=22mm,headheight=15pt]{geometry}
\usepackage{longtable,booktabs,array,microtype,fancyhdr,xcolor,hyperref}
\hypersetup{colorlinks=true,linkcolor=black,urlcolor=blue!45!black}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small Tensor calculations}\fancyhead[R]{\small Ricci flow and warp geometry}
\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}
\setlength{\emergencystretch}{3em}\allowdisplaybreaks[4]
\title{Tensor Calculations and Verification\\[2mm]\large Computational Companion to Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry}
\author{Osvaldo L. Santos-Pereira\\\small Physics Institute, Universidade Federal do Rio de Janeiro}
\date{7 December 2026}
\begin{document}\maketitle
\noindent This report is generated by \texttt{src/verify\_all\_tensors.py}. It displays computed tensor components and records exact residuals against the manuscript formulas. The metric is differentiated before imposing a vacuum equation, a symmetry restriction or a source model. The component convention is $(-+++)$ with the sign-reversed shift. Physical coordinate time $t$ and Ricci-flow parameter $\lambda$ are independent. Connection coefficients depend on coordinates and are not tensor components; they are used here to construct curvature independently.

The independent connection and Riemann components are printed below. Full component tables, including symmetry-related entries and each individual residual, are stored in \texttt{tensor\_results.json}. A zero residual verifies the stated identity under its assumptions. It does not prove an existence theorem, nonlinear convergence, global chart injectivity, entropy admissibility, or a boundary prescription. The coverage index identifies definitions and analytical statements separately.

\tableofcontents\clearpage
\section{Reproduction and exact-check summary}
''']
    total=sum(r['scalar_residuals'] for r in records)
    out.append(f"The run contains {len(records)} calculation groups and {total} scalar residual evaluations. Every residual is recomputed; the program exits unsuccessfully if a nonzero residual or an unmapped tensor calculation remains. Component evaluations are not counts of independent physical theorems. The following summary gives the evaluated status.\n")
    out.append(r'\begin{longtable}{@{}p{.10\textwidth}>{\raggedright\arraybackslash}p{.63\textwidth}r l@{}}\toprule Group & Calculation & Residuals & Status\\\midrule\endhead')
    for r in records:out.append(codes[r['id']]+' & '+tex(r['title'])+f" & {r['scalar_residuals']} & {r['status']}"+r'\\')
    out.append(r'\bottomrule\end{longtable}')
    out.append('The software versions are Python '+tex(packet['metadata']['python'])+' and SymPy '+tex(packet['metadata']['sympy'])+'. The manuscript input is identified by SHA-256 '+r'\nolinkurl{'+packet['metadata']['manuscript_sha256']+'}'+'. The calculation source hashes are recorded in the JSON manifest.\n')
    out.append(r'''\section{Notation for component output}
Repeated arguments of undefined field functions are suppressed in the component displays. Their full argument signatures remain in the JSON expressions and are listed here. The notation $\partial_{t x}\beta$ means the mixed derivative $\partial_t\partial_x\beta$, and repeated derivative indices indicate repeated coordinate differentiation. An indexed bracket around a matrix expression denotes its row and column in the declared coordinate or orthonormal-frame order. The normal frame is $(n,\partial_x,\partial_y,\partial_z)$ unless a different chart is explicitly stated. There are forty connection slots symmetric in the two lower indices, ten independent components of each symmetric rank-two tensor, and twenty independent algebraic Riemann components in four dimensions. The complete Riemann table and its first Bianchi residuals are included in the machine-readable output.
\begin{longtable}{@{}p{.25\textwidth}p{.69\textwidth}@{}}\toprule Field & Argument signature\\\midrule\endhead
''')
    for name,args in packet['function_signatures']:
        out.append('$'+name+'$ & $'+args+r'$\\')
    out.append(r'\bottomrule\end{longtable}')
    for r in records:
        out.append(r'\section{'+codes[r['id']]+': '+tex(r['title'])+'}'+r'\label{group:'+r['id']+'}')
        out.append(tex(r.get('method','The displayed quantities are computed from the stated definitions and compared with independently formed expressions.'))+'\n\n')
        if r.get('assumptions'):out.append('Assumptions: '+tex(' '.join(r['assumptions']))+'\n\n')
        out.append('The manuscript correspondence is indexed in Section~\\ref{sec:coverage}, under calculation group '+codes[r['id']]+'.\n\n')
        out.append(f"Exactly {r['scalar_residuals']} scalar residual evaluations have status {r['status']}. All individual residuals and their names are retained in the JSON output.\n\n")
        n=len(r['expressions'])
        if n:out.append(r'The computed components and auxiliary quantities are given in Eqs.~\eqref{out:'+r['id']+':0}--\\eqref{out:'+r['id']+':'+str(n-1)+'}.\n')
        for i,field in enumerate(r['expressions']):
            chunks=field['latex_lines'];name=math_name(field['name'],field['index'])
            out.append(r'\begin{align}')
            for j,line in enumerate(chunks):
                left=(name+'&=') if j==0 else r'&\quad{}'
                tail=(r'\label{out:'+r['id']+':'+str(i)+'}') if j==len(chunks)-1 else r'\nonumber\\'
                out.append(left+line+tail)
            out.append(r'\end{align}')
        if r.get('limitations'):out.append('Scope: '+tex(' '.join(r['limitations']))+'\n\n')
    out.append(r'\section{Coverage of the manuscript}\label{sec:coverage}')
    out.append('Every labelled display is catalogued below. EXACT CHECK means a stated component or differential identity was evaluated under the calculation assumptions, not that a global theorem was proved. MODEL LAW, DEFINITION and DOMAIN/ANALYSIS entries deliberately make no such claim. GROUP LABEL entries identify parent subequation groups.\n')
    out.append(r'\begin{longtable}{@{}>{\raggedright\arraybackslash}p{.39\textwidth}p{.09\textwidth}>{\raggedright\arraybackslash}p{.23\textwidth}>{\raggedright\arraybackslash}p{.20\textwidth}@{}}\toprule Label & Paper & Scope & Check groups\\\midrule\endhead')
    for row in rows:
        out.append(code_label(row['label'])+' & '+tex(str(row.get('number','')))+' & '+tex(row['status'])+' & '+', '.join(codes[s] for s in row['checks'])+r'\\')
    out.append(r'\bottomrule\end{longtable}\end{document}')
    (OUT/'tensor_calculations.tex').write_text('\n'.join(out))


def compile_pdf(command, directory=OUT, filename='tensor_calculations.tex'):
    cmd=shlex.split(command)
    for i in range(2):
        result=subprocess.run(cmd+['-interaction=nonstopmode','-halt-on-error',filename],cwd=directory,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (directory/f'latex_pass_{i+1}.txt').write_text(result.stdout)
        if result.returncode:raise RuntimeError(f'LaTeX compilation failed for {directory/filename}; inspect the captured pass output.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf',action='store_true',help='Compile the calculation and table reports twice.')
    parser.add_argument('--latex-command',default='pdflatex',help='LaTeX executable and optional arguments, parsed without a shell.')
    parser.add_argument('--render-only',action='store_true',help='Re-render the last JSON result without recomputing tensors.')
    args=parser.parse_args();OUT.mkdir(exist_ok=True)
    logpath=OUT/('report_render.log' if args.render_only else 'verification_run.log')
    logpath.write_text('')
    def emit(message):
        print(message,flush=True)
        with logpath.open('a') as f:f.write(message+'\n')
    if args.render_only:packet=json.loads((OUT/'tensor_results.json').read_text())
    else:
        start=time.perf_counter();records=[];signatures=set()
        from tensor_geometry_checks import run_checks as geometry
        from tensor_additional_checks import run_checks as additional
        from tensor_flow_checks import run_checks as flow
        for title,run in [('coordinate geometry',geometry),('foliation, sources and junctions',additional),('flow and benchmark',flow)]:
            emit('Computing '+title+'...')
            for raw in run():
                for value in raw['expressions'].values():
                    values=list(value) if isinstance(value,sp.MatrixBase) else [value]
                    for v in values:
                        if isinstance(v,sp.Basic):
                            for f in v.atoms(AppliedUndef):
                                signatures.add((PRINTER.doprint(f),sp.latex(f)))
                record=pack_record(raw);records.append(record)
                emit(record['id']+': '+record['status']+f" ({record['scalar_residuals']} scalar residuals)")
        spec=json.loads((ROOT/'src/tensor_coverage_spec.json').read_text())
        labels=set(re.findall(r'\\label\{(eq:[^}]+)\}',(ROOT/'paper/ricci_flow_alcubierre.tex').read_text()))
        expected={r['label'] for r in spec['equations']}
        if labels!=expected:raise RuntimeError('Coverage inventory differs from the current manuscript; update its specification.')
        codehashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'src').glob('*.py'))}
        packet={'schema_version':1,'metadata':{'generated_utc':datetime.now(timezone.utc).isoformat(),'python':platform.python_version(),'sympy':sp.__version__,'elapsed_seconds':time.perf_counter()-start,'manuscript_sha256':hashlib.sha256((ROOT/'paper/ricci_flow_alcubierre.tex').read_bytes()).hexdigest(),'source_sha256':codehashes},
                'records':records,'function_signatures':sorted(signatures),'coverage':coverage(spec,records),'limits':spec['limits']}
        (OUT/'tensor_results.json').write_text(json.dumps(packet,indent=2))
        summary={'groups':len(records),'scalar_residuals':sum(r['scalar_residuals'] for r in records),'failed_groups':[r['id'] for r in records if r['status']!='PASS'],'unmapped_tensor_labels':[r['label'] for r in packet['coverage'] if r['status']=='MISSING'],'equation_labels':len(labels),'elapsed_seconds':packet['metadata']['elapsed_seconds']}
        (OUT/'summary.json').write_text(json.dumps(summary,indent=2))
    from export_research_tables import export_tables
    counts=export_tables(packet, ROOT)
    emit('Exported root-level tables and component data: '+json.dumps(counts,sort_keys=True))
    render(packet)
    if args.pdf:
        compile_pdf(args.latex_command)
        compile_pdf(args.latex_command, ROOT/'tables', 'results_tables.tex')
    failed=[r['id'] for r in packet['records'] if r['status']!='PASS'];missing=[r['label'] for r in packet['coverage'] if r['status']=='MISSING']
    if failed or missing:emit(json.dumps({'failed_groups':failed,'unmapped_tensor_labels':missing},indent=2));return 1
    emit('All exact residuals vanish; every displayed calculation is mapped or explicitly scoped.');return 0


if __name__=='__main__':raise SystemExit(main())
