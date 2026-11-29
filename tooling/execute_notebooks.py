"""Execute the 7 source notebooks from project root in a reproducible kernel."""
from __future__ import annotations
from pathlib import Path
import nbformat
from nbclient import NotebookClient
import sys,traceback
R=Path(__file__).resolve().parents[1]
paths=[
 '01_member2_preprocessing.ipynb','01_team_data_exploration.ipynb',
 '02_member1_q1_q2.ipynb','02_member2_q3_delivery.ipynb',
 '02_member2_q4_sustainability.ipynb','02_member3_q5_duplicates.ipynb',
 '03_member3_q6_ml.ipynb'
]
for i,name in enumerate(paths,1):
 p=R/'notebooks'/name
 print(f'EXECUTING ({i}/{len(paths)}): {name}',flush=True)
 try:
  nb=nbformat.read(p,as_version=4)
  nbformat.validate(nb)
  NotebookClient(nb,timeout=700,kernel_name='python3',resources={'metadata':{'path':str(R)}}).execute()
  nbformat.write(nb,p)
  print(f'DONE: {name} ({sum(len(c.get("outputs",[])) for c in nb.cells)} outputs)',flush=True)
 except Exception as exc:
  print(f'FAILED: {name}: {exc}',file=sys.stderr,flush=True)
  traceback.print_exc()
  raise
