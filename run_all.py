"""Run the Route A checks, generate the figures and seal the evidence record."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import io
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time
import traceback

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from paths import ROOT, ASSETS, TABLES, FIGURES, DATA, LOGS, MANUSCRIPT, read_csv, write_csv

SCRIPTS = {
    "symbolic_verification": (),
    "check_manuscript": (),
    "check_new": ("symbolic_checks", "stationary_identities"),
    "slab_flow": ("subluminal_flow", "subluminal_summary", "superluminal_mass_law", "superluminal_summary"),
    "asym": ("curvature_decay",),
    "create_figures": ("analytic_figures",),
    "figs_explain": ("geometry_maps",),
    "fig_flow_profiles": ("profile_samples",),
}
PLOTS = {
    "characteristics": "create_figures",
    "rigid_wall": "create_figures",
    "fig_cones_killing_norm": "figs_explain",
    "fig_flow_maps": "figs_explain",
    "fig_flow_profiles": "fig_flow_profiles",
}
TABLE_MAP = {name + ".csv": f"src/{script}.py" for script, names in SCRIPTS.items()
             for name in names}
TABLE_MAP["symbolic_checks.csv"] = " + ".join("src/" + k + ".py" for k in list(SCRIPTS)[:3])
MANIFEST = ASSETS / "manifest.csv"
ZERO = "0" * 64
PINS = {"python": "3.12.16", "numpy": "2.3.5", "scipy": "1.17.0",
        "sympy": "1.14.0", "matplotlib": "3.10.8"}


def environment_versions():
    """Record the runtime, including deviations from the reference build."""
    versions = {"python": platform.python_version()}
    for package in PINS:
        if package != "python":
            try:
                versions[package] = importlib.metadata.version(package)
            except importlib.metadata.PackageNotFoundError:
                versions[package] = "not installed"
    return versions


def git_version():
    """Only attribute a run to a commit when the computational sources match."""
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT, text=True,
                                       stderr=subprocess.DEVNULL).strip()
    try:
        if Path(git("rev-parse", "--show-toplevel")).resolve() != ROOT:
            return "unversioned"
        head = git("rev-parse", "HEAD")
        changes = git("status", "--porcelain", "--", "src", "run_all.py",
                      "environment.yml", "requirements.txt", "manuscript/ricci_flow_routeA.tex")
        return head + ("-modified" if changes else "")
    except (FileNotFoundError, subprocess.CalledProcessError):
        return "unversioned"


def digest(path):
    with path.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()


def producers():
    outputs = {
        MANIFEST: "run_all.py",
        ASSETS / "README.md": "src/documentation.py",
        DATA / "slab_flow.json.xz": "src/slab_flow.py",
        DATA / "slab_flow.json.xz.sha256": "src/slab_flow.py",
        TABLES / "summary.csv": "run_all.py",
        LOGS / "run_all.log": "run_all.py",
    }
    outputs.update({LOGS / (s + ".log"): f"src/{s}.py" for s in SCRIPTS})
    outputs.update({TABLES / k: v for k, v in TABLE_MAP.items()})
    for name, script in PLOTS.items():
        for ext in ("pdf", "png"):
            outputs[FIGURES / f"{name}.{ext}"] = f"src/{script}.py"
    return outputs


def csv_bytes(rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def utc(t):
    return datetime.fromtimestamp(t, timezone.utc).isoformat(timespec="seconds")


def seal(commit, versions):
    """Self row hashes a canonical copy with only its own digest zeroed."""
    rows = []
    version_fields = {f"{name}_version": value for name, value in versions.items()}
    for path, script in sorted(producers().items()):
        own = path == MANIFEST
        rows.append(dict(path=path.relative_to(ROOT).as_posix(), producing_script=script,
                         sha256=ZERO if own else digest(path),
                         size_bytes=0 if own else path.stat().st_size,
                         generated_utc=utc(time.time() if own else path.stat().st_mtime),
                         git_commit=commit, hash_scope="self-field-zeroed" if own else "file",
                         **version_fields))
    own = next(row for row in rows if row["hash_scope"] == "self-field-zeroed")
    while own["size_bytes"] != len(csv_bytes(rows)):
        own["size_bytes"] = len(csv_bytes(rows))
    own["sha256"] = hashlib.sha256(csv_bytes(rows)).hexdigest()
    MANIFEST.write_bytes(csv_bytes(rows))


def verify():
    with MANIFEST.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expected = {p.relative_to(ROOT).as_posix() for p in producers()}
    actual = {p.relative_to(ROOT).as_posix() for p in ASSETS.rglob("*") if p.is_file()}
    if len(rows) != len(expected) or {row["path"] for row in rows} != expected or actual != expected:
        raise ValueError("Manifest and generated file inventories disagree")
    for row in rows:
        path = ROOT / row["path"]
        if path.is_symlink() or path.stat().st_size != int(row["size_bytes"]):
            raise ValueError(f"Size or file type mismatch for {path.name}")
        if path == MANIFEST:
            copy = [dict(r, sha256=ZERO) if r is row else r for r in rows]
            if csv_bytes(rows) != path.read_bytes():
                raise ValueError("Unexpected manifest serialisation")
            value = hashlib.sha256(csv_bytes(copy)).hexdigest()
        else:
            value = digest(path)
        if value != row["sha256"]:
            raise ValueError(f"Digest mismatch for {row['path']}")
    archive = DATA / "slab_flow.json.xz"
    if (DATA / (archive.name + ".sha256")).read_text().split() != [digest(archive), archive.name]:
        raise ValueError("Compressed solution checksum mismatch")
    return len(rows)


def summarise():
    """Count table rows once per table and deduplicate the stationary view."""
    summary, distinct = [], {}
    ledger = {r["check_id"]: r for r in read_csv("symbolic_checks.csv")}
    for table in TABLE_MAP:
        rows = read_csv(table)
        if not rows or any(r.get("status") not in ("PASS", "FAIL") or
                           not r.get("tolerance") for r in rows):
            raise ValueError(f"Missing evidence, tolerance or verdict in {table}")
        seen = set()
        for i, r in enumerate(rows):
            key = r.get("check_id", f"{table}#{i}")
            if not key or key in seen:
                raise ValueError(f"Invalid check identifier: {key!r} in {table}")
            seen.add(key)
            if table == "stationary_identities.csv":
                if ledger.get(key) != r:
                    raise ValueError(f"Inconsistent stationary check: {key}")
                continue
            if key in distinct:
                raise ValueError(f"Duplicate primary check: {key}")
            distinct[key] = r["status"]
        passed = sum(r["status"] == "PASS" for r in rows)
        summary.append(dict(table=table, checks=len(rows), passed=passed, failed=len(rows)-passed,
                            status="PASS" if passed == len(rows) else "FAIL", tolerance=0))
    write_csv("summary.csv", summary)
    return len(distinct), sum(s == "PASS" for s in distinct.values())


def run():
    # Refuse unsupported interpreters before replacing any existing evidence.
    if sys.version_info[:2] != (3, 12):
        print(f"Python 3.12.x is required. Found {platform.python_version()}.", file=sys.stderr)
        return 1
    start = time.perf_counter()
    commit = git_version()
    # A rerun may replace generated files, but never discard an unrecognised file.
    expected = set(producers())
    extras = [p for p in ASSETS.rglob("*") if p.is_symlink() or (p.is_file() and p not in expected)]
    if extras or ASSETS.is_symlink():
        raise ValueError(f"Unrecognised files under assets: {extras}")
    for folder in (LOGS, TABLES, FIGURES, DATA):
        folder.mkdir(parents=True, exist_ok=True)
    # Invalidate old evidence before opening new output streams.
    for p in expected:
        p.unlink(missing_ok=True)
    with (LOGS / "run_all.log").open("w", encoding="utf-8", newline="\n") as master:
        def log(message):
            print(message, flush=True)
            print(message, file=master, flush=True)

        try:
            versions = environment_versions()
            log(f"Start {utc(time.time())} | commit {commit}")
            log("Environment " + ", ".join(f"{k}={v}" for k, v in versions.items()))
            for name, pinned in PINS.items():
                if versions[name] != pinned:
                    log(f"WARNING: {name}={versions[name]} differs from reference {pinned}. "
                        "Continuing with the same acceptance criteria.")
            env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                       PYTHONHASHSEED="0", MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1",
                       MKL_NUM_THREADS="1", OMP_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
            failures = []
            for name in SCRIPTS:
                before = time.perf_counter()
                script = f"src/{name}.py"
                log(f"\nRunning {script}")
                with (LOGS / (name + ".log")).open("w", encoding="utf-8", newline="\n") as stream:
                    with subprocess.Popen([sys.executable, "-B", "-u", str(ROOT / script)],
                                          cwd=ROOT, env=env, stdout=subprocess.PIPE,
                                          stderr=subprocess.STDOUT, text=True,
                                          encoding="utf-8", errors="replace") as proc:
                        for line in proc.stdout:
                            stream.write(line)
                            master.write(line)
                        result = proc.wait()
                if result:
                    failures.append(script)
                log(f"{script} | exit {result} | {time.perf_counter()-before:.2f} s")
            total, passed = summarise()
            overall = "PASS" if total and total == passed and not failures else "FAIL"
            if failures:
                log("Nonzero exits: " + ", ".join(failures))
            (MANUSCRIPT / "figs").mkdir(parents=True, exist_ok=True)
            for name in PLOTS:
                shutil.copyfile(FIGURES / (name + ".pdf"), MANUSCRIPT / "figs" / (name + ".pdf"))
            elapsed = time.perf_counter() - start
            from documentation import render
            render(elapsed, commit, overall, total, passed)
            log(f"End {utc(time.time())} | script time {elapsed:.2f} s")
            log(f"Overall {overall} | {total} distinct checks | {passed} passed | {total-passed} failed")
        except Exception:
            log(traceback.format_exc())
            log("Overall FAIL | incomplete evidence")
            return 1
    seal(commit, versions)
    verify()
    return int(overall != "PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Verify the existing record without rerunning")
    args = parser.parse_args()
    try:
        if args.verify:
            print(f"Verified {verify()} files including the canonical manifest and archive sidecar.")
        else:
            raise SystemExit(run())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
