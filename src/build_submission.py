"""Build a self-contained journal source package from the current paper.

Run after compiling the manuscript: python src/build_submission.py
The submission uses figs/ for vector illustrations and code/ for its scripts;
the research repository retains its root-level src/ and PNG figures/ folders.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CODE_FILES = (
    'asym.py', 'check_new.py', 'check_manuscript.py', 'check_examples.py',
    'symbolic_verification.py', 'verify_zhao_benchmark.py', 'geom.py',
    'slab_flow.py', 'figs.py', 'create_figures.py',
)
README = """# Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry

Journal source package by Osvaldo L. Santos-Pereira, Physics Institute,
Universidade Federal do Rio de Janeiro.

The main LaTeX file, PDF, bibliography, compiled bibliography and original
vector figures are included. The supporting scripts are in `code/`.
`manifest.json` records the SHA-256 of every payload file.

## Compile the manuscript

Run in this directory with a standard pdfLaTeX/BibTeX installation:

```sh
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
bibtex ricci_flow_alcubierre
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
```

## Reproduce the supporting calculations

```sh
python -m pip install -r requirements.txt
python code/symbolic_verification.py
python code/check_manuscript.py
python code/check_new.py
python code/check_examples.py
python code/verify_zhao_benchmark.py
python code/asym.py
```

`asym.py` uses the manuscript's curvature-decay coefficient and computes the
wide-domain samples independently. Physical time and the auxiliary flow
parameter remain separate. The symbolic checks establish identities under
their stated assumptions; the numerical results do not prove nonlinear
convergence or construct the superluminal exterior.

To regenerate numerical figure data, run `python code/slab_flow.py` and then
`python code/figs.py`. The large intermediate dataset is generated in `data/`;
new PNG figures go to `figures/generated/`. The original vector figures used
by the manuscript remain in `figs/`. Earlier check scripts print diagnostic
results, so their output must be inspected.
"""


def build(root: Path, destination: Path, bbl: Path | None = None) -> dict:
    paper = root / 'paper'
    source = paper / 'ricci_flow_alcubierre.tex'
    text = source.read_text(encoding='utf-8')
    figures = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', text)
    if len(figures) != 6 or not all(name.startswith('figs/') and name.endswith('.pdf') for name in figures):
        raise ValueError('The submission must reference its six vector figures in figs/.')
    paths = {
        'ricci_flow_alcubierre.tex': source,
        'ricci_flow_alcubierre.pdf': paper / 'ricci_flow_alcubierre.pdf',
        'references.bib': paper / 'references.bib',
        'ricci_flow_alcubierre.bbl': bbl or paper / 'ricci_flow_alcubierre.bbl',
        'requirements.txt': root / 'requirements.txt',
    }
    paths.update({name: paper / name for name in figures})
    paths.update({'code/' + name: root / 'src' / name for name in CODE_FILES})
    missing = [str(path) for path in paths.values() if not path.is_file()]
    if missing:
        raise FileNotFoundError('Compile the paper before packaging; missing: ' + ', '.join(missing))
    payload = {name: path.read_bytes() for name, path in paths.items()}
    payload['README.md'] = README.encode('utf-8')
    manifest = {
        'project': 'Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry',
        'files': {name: {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
                  for name, data in sorted(payload.items())},
    }
    payload['manifest.json'] = (json.dumps(manifest, indent=2) + '\n').encode('utf-8')
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix('.tmp.zip')
    with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(payload.items()):
            archive.writestr(name, data)
    with zipfile.ZipFile(temporary) as archive:
        if archive.testzip() is not None:
            raise RuntimeError('Submission ZIP failed its CRC check.')
        for name, record in manifest['files'].items():
            if hashlib.sha256(archive.read(name)).hexdigest() != record['sha256']:
                raise RuntimeError('Submission checksum mismatch: ' + name)
        forbidden = {'diagnose_verification.py', 'VERIFICATION_REPORT_2026-12-07.md'}
        if any(Path(name).name in forbidden for name in archive.namelist()):
            raise RuntimeError('A research-only diagnostic entered the submission.')
    temporary.replace(destination)
    return {'archive': str(destination), 'files': len(payload), 'bytes': destination.stat().st_size}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'paper' / 'submission.zip')
    parser.add_argument('--bbl', type=Path, help='Use a compiled bibliography from an isolated build.')
    args = parser.parse_args()
    print(json.dumps(build(ROOT, args.output, args.bbl), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
