"""Group runner: execute shared preprocessing and questions Q1–Q6.

Usage: python -m src.run_all [--skip-ml]. Existing member-2 modules are reused.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .preprocessing import (build_analysis_ready,collapse_product_days,quality_overview,
                            read_source,save_analysis_ready)
from .q5_duplicates import run_q5
from .q1_missing import run_q1
from .q3_delivery import run_q3
from .q2_endings import run_q2
from .q4_badges import run_q4


def run(root:Path,skip_ml:bool=False):
    root=root.resolve()
    rawfile=root/'data/raw/amazon_products_sales_data_uncleaned.csv'
    cleanfile=root/'data/raw/amazon_products_sales_data_cleaned.csv'
    raw=read_source(rawfile);clean=read_source(cleanfile)
    ready=build_analysis_ready(clean)
    snapshot=collapse_product_days(ready)
    save_analysis_ready(ready,root/'data/processed/analysis_ready.csv')
    figures=root/'outputs/figures';tables=root/'outputs/tables'
    figures.mkdir(parents=True,exist_ok=True);tables.mkdir(parents=True,exist_ok=True)
    calls=[('source_quality',lambda:quality_overview(raw,clean,ready,snapshot)),
           ('q1_results',lambda:run_q1(ready,raw,figures,tables)),
           ('q2_results',lambda:run_q2(ready,figures,tables)),
           ('q3_results',lambda:run_q3(snapshot,figures,tables)),
           ('q4_results',lambda:run_q4(snapshot,figures,tables)),
           ('q5_results',lambda:run_q5(ready,figures,tables))]
    if not skip_ml:
        # Lazy import permits questions Q1–Q5 to run without scikit-learn.
        from .q6_ml import run_q6
        calls.append(('q6_results',lambda:run_q6(ready,figures,tables)))
    result={}
    for name,func in calls:
        print(f'Running {name}...',flush=True)
        value=func();result[name]=value
        (tables/(name+'.json')).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf8')
        print(f'  done: {name}',flush=True)
    return result


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',default='.')
    ap.add_argument('--skip-ml',action='store_true',help='Prepare and analyze all five non-ML questions')
    args=ap.parse_args()
    result=run(Path(args.root),args.skip_ml)
    print('Completed:',', '.join(result))

if __name__=='__main__':main()
