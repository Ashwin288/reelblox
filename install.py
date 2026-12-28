"""Install the bundled skill with Python 3.9+. No network or elevated access."""
import argparse, shutil
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--target',choices=['codex','claude'],default='codex')
p.add_argument('--directory',type=Path,help='custom parent skills folder')
a=p.parse_args()
src=Path(__file__).resolve().parent/'skills'/'reelblox'
dst=(a.directory or Path.home()/('.agents' if a.target=='codex' else '.claude')/'skills')/'reelblox'
if dst.exists():
    raise SystemExit(f'Already exists: {dst}. Move the old folder aside before reinstalling.')
shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
print('Installed at',dst)
print('Start a new agent session and ask it to use reelblox.')
