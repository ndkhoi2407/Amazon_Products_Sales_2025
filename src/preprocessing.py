"""Independent preprocessing module for member 2.

A deliberate design decision: preparing the data must not remove rows or
silently impute values. Downstream questions select their own eligible records.
This file was authored for this project, not adapted from the sample ZIP.
"""
from __future__ import annotations

from hashlib import sha1
from pathlib import Path
import re
from urllib.parse import unquote

import numpy as np
import pandas as pd

EXPECTED_CLEAN_COLUMNS = (
    'product_title', 'product_rating', 'total_reviews',
    'purchased_last_month', 'discounted_price', 'original_price',
    'is_best_seller', 'is_sponsored', 'has_coupon',
    'buy_box_availability', 'delivery_date', 'sustainability_tags',
    'product_image_url', 'product_page_url', 'data_collected_at',
    'product_category', 'discount_percentage',
)

# Environmentally relevant topics are derived only from VISIBLE text.
# '+N more' provides no evidence about what the unseen tags say.
ENVIRONMENT_TERMS = (
    'carbon impact', 'energy efficiency', 'forestry practices',
    'safer chemicals', 'recycled materials',
)
AMBIGUOUS_TERMS = ('manufacturing practices', 'sustainability certification')

_ASIN_PATTERN = re.compile(r'/(?:dp|gp/product)/([A-Z0-9]{10})(?:[/?#]|$)', re.I)


def read_source(path: str | Path) -> pd.DataFrame:
    """Read a CSV without modifying it; preserve textual category values."""
    return pd.read_csv(path, low_memory=False)


def product_identifier(url: object, title: object) -> tuple[str, str]:
    """Extract ASIN from decoded Amazon URL; deterministic title hash fallback.

    The fallback is a provisional grouping key, NOT a verified product identifier.
    """
    if pd.notna(url):
        decoded = str(url)
        for _ in range(3):  # Handle /sspa/click?url=%2F...%2Fdp%2FASIN
            updated = unquote(decoded)
            if updated == decoded:
                break
            decoded = updated
        match = _ASIN_PATTERN.search(decoded)
        if match:
            return match.group(1).upper(), 'asin'
    normalized = ' '.join(str(title).casefold().split()) if pd.notna(title) else ''
    return 'title_' + sha1(normalized.encode('utf-8')).hexdigest()[:16], 'title_hash'


def classify_badge(tag: object) -> str:
    """Conservative, explainable classification based on visible label only."""
    if pd.isna(tag) or not str(tag).strip():
        return 'no_badge'
    low = str(tag).casefold()
    if any(term in low for term in ENVIRONMENT_TERMS):
        return 'environmental'
    if any(term in low for term in AMBIGUOUS_TERMS):
        return 'ambiguous'
    return 'other_label'


def build_analysis_ready(cleaned: pd.DataFrame) -> pd.DataFrame:
    """Standardize types and derive features without changing source row count."""
    missing = sorted(set(EXPECTED_CLEAN_COLUMNS) - set(cleaned.columns))
    if missing:
        raise ValueError(f'Cleaned CSV is missing required columns: {missing}')
    df = cleaned.copy()
    df.insert(0, 'source_row_id', np.arange(len(df), dtype='int64'))
    for col in ('product_rating', 'total_reviews', 'purchased_last_month',
                'discounted_price', 'original_price', 'discount_percentage'):
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df['data_collected_at'] = pd.to_datetime(df['data_collected_at'], errors='coerce')
    df['delivery_date'] = pd.to_datetime(df['delivery_date'], errors='coerce')
    df['collection_day'] = df['data_collected_at'].dt.normalize()
    df['delivery_days'] = (df['delivery_date'] - df['collection_day']).dt.days
    ids = [product_identifier(url, title) for url, title in
           zip(df['product_page_url'], df['product_title'])]
    df['product_id'] = [pair[0] for pair in ids]
    df['product_id_origin'] = [pair[1] for pair in ids]
    df['badge_class'] = df['sustainability_tags'].map(classify_badge)
    df['has_any_label'] = df['badge_class'].ne('no_badge')
    df['has_environment_label'] = df['badge_class'].eq('environmental')
    df['has_ambiguous_label'] = df['badge_class'].eq('ambiguous')
    return df


def collapse_product_days(df: pd.DataFrame, keep: str = 'last') -> pd.DataFrame:
    """Select one capture per (product_id, collection_day), without changing df."""
    if keep not in ('first', 'last'):
        raise ValueError('keep must be first or last')
    return (df.sort_values(['data_collected_at', 'source_row_id'], kind='mergesort')
              .drop_duplicates(['product_id', 'collection_day'], keep=keep)
              .sort_values('source_row_id')
              .reset_index(drop=True))


def verify_raw_cleaned_alignment(raw: pd.DataFrame,
                                 cleaned: pd.DataFrame) -> dict:
    """Audit existing Kaggle processing; never claim row-wise alignment blindly."""
    checks = {
        'row_count_raw': len(raw),
        'row_count_cleaned': len(cleaned),
        'raw_columns': list(raw.columns),
        'cleaned_columns': list(cleaned.columns),
    }
    if len(raw) != len(cleaned):
        checks['row_order_aligned'] = False
        return checks
    matching = []
    for r, c in [('title', 'product_title'), ('collected_at', 'data_collected_at')]:
        if r not in raw or c not in cleaned:
            continue
        identical = raw[r].fillna('<NULL>').astype(str).eq(
            cleaned[c].fillna('<NULL>').astype(str))
        checks[f'equal_{r}_vs_{c}'] = int(identical.sum())
        matching.append(bool(identical.all()))
    checks['row_order_aligned'] = bool(matching and all(matching))
    price_raw = raw.get('current/discounted_price')
    price_clean = cleaned.get('discounted_price')
    if price_raw is not None and price_clean is not None:
        checks['raw_current_price_missing'] = int(price_raw.isna().sum())
        checks['cleaned_discounted_price_missing'] = int(price_clean.isna().sum())
        checks['missing_price_difference_needs_investigation'] = (
            checks['raw_current_price_missing'] -
            checks['cleaned_discounted_price_missing']
        )
    return checks


def save_analysis_ready(df: pd.DataFrame, path: str | Path) -> None:
    """Write compact CSV usable by teammates; omit heavy URLs, keep key measures."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    keep = [
        'source_row_id', 'product_id', 'product_id_origin', 'product_title',
        'product_category', 'product_rating', 'total_reviews',
        'purchased_last_month', 'discounted_price', 'original_price',
        'discount_percentage', 'is_sponsored', 'has_coupon', 'is_best_seller',
        'data_collected_at', 'collection_day', 'delivery_date', 'delivery_days',
        'sustainability_tags', 'badge_class', 'has_any_label',
        'has_environment_label', 'has_ambiguous_label',
    ]
    df[keep].to_csv(path, index=False, date_format='%Y-%m-%d %H:%M:%S')


def quality_overview(raw: pd.DataFrame, cleaned: pd.DataFrame,
                     prepared: pd.DataFrame, snapshot: pd.DataFrame) -> dict:
    """Describe sampling, coverage and operations for auditing with the group."""
    count = lambda col: int(prepared[col].notna().sum())
    report = verify_raw_cleaned_alignment(raw, cleaned)
    report.update({
        'prepared_rows': len(prepared),
        'unique_product_ids': int(prepared['product_id'].nunique()),
        'product_day_rows': len(snapshot),
        'fallback_title_hash_rows': int(prepared['product_id_origin'].eq('title_hash').sum()),
        'available_price_rows': count('discounted_price'),
        'available_delivery_rows': count('delivery_date'),
        'available_badge_rows': count('sustainability_tags'),
        'delivery_days_invalid_negative_rows': int(prepared['delivery_days'].lt(0).sum()),
        'snapshot_rule': 'one record per product_id/day, keep chronologically last',
        'missing_policy': 'keep missing as missing; filter only within each question',
    })
    return report
