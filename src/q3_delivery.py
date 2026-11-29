"""Q3: Do advertised delivery lead times differ across price groups,
comparing products within the same product category and capture date?

Observational comparisons; not a causal inference about shipping fees/service.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def _eligible(snapshots: pd.DataFrame, max_delivery_days: int) -> pd.DataFrame:
    valid = snapshots.loc[
        snapshots['discounted_price'].gt(0)
        & snapshots['delivery_days'].between(0, max_delivery_days)
        & snapshots['product_category'].notna()
        & snapshots['collection_day'].notna()
    ].copy()
    valid['capture_date'] = valid['collection_day'].dt.strftime('%Y-%m-%d')
    return valid


def build_price_strata(data: pd.DataFrame, minimum_group_size: int = 30,
                       minimum_per_band: int = 8) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Assign within-(category, date) terciles using actual distinct prices.

    Keep only cells with enough members in both low and high terciles. qcut of
    unique values avoids splitting equal-price products into different bands.
    """
    assigned = []
    stats = []
    for (cat, date), block in data.groupby(['product_category', 'capture_date'], sort=True):
        if len(block) < minimum_group_size or block['discounted_price'].nunique() < 6:
            continue
        ranks = block['discounted_price'].rank(method='average', pct=True)
        bands = pd.cut(ranks, [0, 1/3, 2/3, 1], labels=['Low', 'Mid', 'High'],
                       include_lowest=True)
        local = block.assign(price_band=bands.astype(str))
        low = local.loc[local['price_band'].eq('Low'), 'delivery_days']
        high = local.loc[local['price_band'].eq('High'), 'delivery_days']
        if min(len(low), len(high)) < minimum_per_band:
            continue
        stats.append({
            'category': cat, 'capture_date': date,
            'n_total': len(block), 'n_low': len(low), 'n_high': len(high),
            'low_mean_days': float(low.mean()),
            'high_mean_days': float(high.mean()),
            'high_minus_low_days': float(high.mean()-low.mean()),
            'comparison_weight': int(min(len(low), len(high))),
        })
        assigned.append(local)
    if not assigned:
        raise ValueError('No category-date strata remain; check price and date coverage.')
    return pd.concat(assigned, ignore_index=True), pd.DataFrame(stats)


def summarize_price_effect(cells: pd.DataFrame, bootstrap_draws: int = 500,
                           seed: int = 17104) -> dict:
    """Weighted stratum effects + resampling strata to show uncertainty.

    The interval quantifies variation across category-date strata; it is not an
    estimate of randomized treatment effect and can understate product dependence.
    """
    rng = np.random.default_rng(seed)
    values = cells['high_minus_low_days'].to_numpy(dtype=float)
    weights = cells['comparison_weight'].to_numpy(dtype=float)
    point = float(np.average(values, weights=weights))
    positions = rng.integers(0, len(values), size=(bootstrap_draws, len(values)))
    samples = np.array([np.average(values[idx], weights=weights[idx])
                        for idx in positions])
    low_ci, high_ci = np.quantile(samples, [.025, .975])
    return {
        'difference_high_minus_low_days': point,
        'ci95_low': float(low_ci), 'ci95_high': float(high_ci),
        'bootstrap_draws': bootstrap_draws,
        'valid_strata': len(cells),
        'covered_categories': int(cells['category'].nunique()),
        'covered_capture_dates': int(cells['capture_date'].nunique()),
    }


def run_q3(snapshots: pd.DataFrame, figures_dir: Path,
           tables_dir: Path, max_delivery_days: int = 45) -> dict:
    figures_dir.mkdir(parents=True, exist_ok=True)
    tables_dir.mkdir(parents=True, exist_ok=True)
    valid = _eligible(snapshots, max_delivery_days)
    assigned, cells = build_price_strata(valid)
    outcome = summarize_price_effect(cells)
    outcome.update({
        'question': 'Q3: Delivery lead times and within-category/date price terciles',
        'product_day_rows': len(snapshots),
        'eligible_rows': len(valid),
        'analyzed_rows': len(assigned),
        'missing_delivery_rows': int(snapshots['delivery_date'].isna().sum()),
        'missing_discounted_price_rows': int(snapshots['discounted_price'].isna().sum()),
        'leadtime_upper_bound_days': max_delivery_days,
        'comparison_scope': 'within product category and collection day',
        'delivery_days_definition': 'delivery_date minus collection_day, in calendar days',
    })
    # Compute category summaries explicitly for stable pandas compatibility.
    cat_records = []
    for name, group in cells.groupby('category', sort=True):
        cat_records.append({
            'category': name, 'n_strata': len(group),
            'comparison_weight_sum': int(group['comparison_weight'].sum()),
            'high_minus_low_days': float(np.average(group['high_minus_low_days'],
                                                    weights=group['comparison_weight']))
        })
    categories = pd.DataFrame(cat_records).sort_values('high_minus_low_days')
    cells.to_csv(tables_dir / 'q3_strata_effects.csv', index=False)
    categories.to_csv(tables_dir / 'q3_category_effects.csv', index=False)
    band_stats = (assigned.groupby('price_band', as_index=False)['delivery_days']
                  .agg(n='count', average='mean', median='median'))
    band_stats.to_csv(tables_dir / 'q3_price_band_summary.csv', index=False)

    # Most estimated delivery dates cluster at exactly 11 calendar days. A
    # regular boxplot collapses to flat lines and hides this concentration; use
    # interval shares instead to show the complete distribution more clearly.
    assigned['lead_time_bucket'] = pd.cut(
        assigned['delivery_days'], [-1, 9, 11, max_delivery_days+1],
        labels=['0-9 days', '10-11 days', '12+ days'], include_lowest=True)
    bucket = (pd.crosstab(assigned['price_band'], assigned['lead_time_bucket'],
                         normalize='index').reindex(['Low', 'Mid', 'High'], fill_value=0)
              .fillna(0)*100)
    bucket.to_csv(tables_dir / 'q3_delivery_interval_percentages.csv')
    fig, ax = plt.subplots(figsize=(9, 5.5))
    x = np.arange(3)
    offset = np.zeros(3)
    color_list = ['#67A9A0', '#55799E', '#D09A67']
    for name, color in zip(['0-9 days', '10-11 days', '12+ days'], color_list):
        values = bucket.get(name, pd.Series(0,index=bucket.index)).to_numpy()
        ax.bar(x, values, bottom=offset, label=name, color=color, width=.54)
        offset = offset + values
    ax.set_xticks(x, ['Low','Mid','High'])
    ax.set_ylim(0, 100)
    ax.set_xlabel('Price tercile within the same category and date')
    ax.set_ylabel('Share of eligible product-day records (%)')
    ax.set_title('Q3 | Expected delivery intervals by relative price')
    ax.legend(title='Estimated delivery', loc='upper right')
    ax.grid(axis='y', alpha=.20)
    fig.tight_layout()
    fig.savefig(figures_dir / 'q3_01_delivery_intervals.png', dpi=175)
    plt.close(fig)

    plt.figure(figsize=(10, max(5, .4*len(categories)+1)))
    plt.barh(categories['category'], categories['high_minus_low_days'],
             color='#4A7398')
    plt.axvline(0, color='#333333', linewidth=1)
    plt.xlabel('High - low price mean delivery time (days)')
    plt.ylabel('Product category')
    plt.title('Q3 | Category-specific difference after date stratification')
    plt.grid(axis='x', alpha=.22)
    plt.tight_layout()
    plt.savefig(figures_dir / 'q3_02_category_effects.png', dpi=175)
    plt.close()

    missing = (snapshots.assign(delivery_known=snapshots['delivery_date'].notna())
               .groupby('product_category', as_index=False)['delivery_known'].mean()
               .sort_values('delivery_known'))
    missing['delivery_missing_percent'] = 100*(1-missing.delivery_known)
    missing[['product_category', 'delivery_missing_percent']].to_csv(
        tables_dir / 'q3_missing_delivery_by_category.csv', index=False)
    plt.figure(figsize=(10, 6))
    plt.barh(missing['product_category'], missing['delivery_missing_percent'],
             color='#C38450')
    plt.xlabel('Snapshots with no delivery date (%)')
    plt.title('Q3 | Missing delivery dates may cause selection bias')
    plt.tight_layout()
    plt.savefig(figures_dir / 'q3_03_missingness.png', dpi=175)
    plt.close()
    return outcome
