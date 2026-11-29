"""One-command reproducible runner: python -m src.run_member2"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .preprocessing import (
    build_analysis_ready, collapse_product_days, quality_overview,
    read_source, save_analysis_ready,
)
from .q3_delivery import run_q3
from .q4_badges import run_q4


def run(root: Path, max_days: int = 45) -> dict:
    root = root.resolve()
    raw_path = root/'data/raw/amazon_products_sales_data_uncleaned.csv'
    clean_path = root/'data/raw/amazon_products_sales_data_cleaned.csv'
    for path in [raw_path, clean_path]:
        if not path.exists():
            raise FileNotFoundError(f'Missing source CSV: {path}')
    raw = read_source(raw_path)
    clean = read_source(clean_path)
    analysis = build_analysis_ready(clean)
    snapshot = collapse_product_days(analysis)
    quality = quality_overview(raw, clean, analysis, snapshot)
    processed = root/'data/processed/analysis_ready.csv'
    save_analysis_ready(analysis, processed)
    tables = root/'outputs/tables'
    figs = root/'outputs/figures'
    tables.mkdir(parents=True, exist_ok=True)
    for name, report in [
        ('source_quality.json', quality),
        ('q3_results.json', run_q3(snapshot, figs, tables, max_delivery_days=max_days)),
        ('q4_results.json', run_q4(snapshot, figs, tables)),
    ]:
        with (tables/name).open('w', encoding='utf8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
    return {
        'source': (str(raw_path), str(clean_path)),
        'analysis_ready_csv': str(processed),
        'quality': quality,
        'output_figures': str(figs), 'output_tables': str(tables),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description='Prepare and analyze member-2 Q3/Q4')
    ap.add_argument('--root', default='.', help='Project root containing data/raw')
    ap.add_argument('--max-delivery-days', type=int, default=45)
    args = ap.parse_args()
    report = run(Path(args.root), max_days=args.max_delivery_days)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
