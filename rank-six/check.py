"""Regenerate the rank-six RUP certificates and check them against the reference CNFs."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT / 'inputs/cases.json').read_bytes())


def run(*args):
    subprocess.run([str(x) for x in args], check=True, cwd=ROOT)


def main(out, quick):
    compiler = os.environ.get('CXX', 'c++')
    suffix = '.exe' if os.name == 'nt' else ''
    solver, audit = (out / (n + suffix) for n in ('derive', 'audit'))
    for exe in (solver, audit):
        run(compiler, '-std=c++17', '-O2', '-UNDEBUG', ROOT / (exe.stem + '.cpp'), '-o', exe)
    # Construct one complete symbol table first, including the 220 V atoms.
    order = sorted(CASES, key=lambda case: case[0] != '3a')
    if order[0] != ['3a', 3, 2, 0]:
        raise ValueError('expected 3a first')
    total = 0
    for name, k, e, rule in order:
        print('Generating', name, flush=True)
        run(solver, k, e, rule, out / name)
        if name == '3a':
            run(sys.executable, '-E', '-B', '-X', 'utf8', ROOT / 'axioms.py', out)
            full = (out / '3a.map').read_bytes().splitlines()
        current = (out / (name + '.map')).read_bytes().splitlines()
        expected = [line for line in full if k != 6 or not line.startswith(b'V ')]
        if current != expected:
            raise ValueError('variable map differs in ' + name)
        proof = out / (name + '.rup')
        data = proof.read_bytes()
        if not data.endswith(b'\n0\n'):
            raise ValueError('missing final empty clause')
        total += data.count(b'\n')
        print('Proof SHA-256', name, hashlib.sha256(data).hexdigest(), flush=True)
        run(audit, out / (name + '.cnf'), proof)
        if quick:
            print('Single-case check only. Run without --quick for the theorem.')
            return
    print('PASS all 12 reference refutations,', total, 'raw proof lines')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='only reconstruct and replay case 3a')
    parser.add_argument('--keep', type=Path, help='save inputs and proofs in a NEW directory')
    options = parser.parse_args()
    if options.keep:
        options.keep.mkdir(parents=True, exist_ok=False)
        main(options.keep.resolve(), options.quick)
    else:
        with tempfile.TemporaryDirectory(prefix='rainbow-') as d:
            main(Path(d).resolve(), options.quick)
