"""Q4: How much does sustainability-label counting change when the
observed badge text is classified as environmental vs other labels?

Label taxonomy does not independently verify an environmental certification.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


CLASSES = ['environmental', 'ambiguous', 'other_label', 'no_badge']


def _wilson(x: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson approximate 95% CI for a binomial proportion."""
    if n == 0:
        return (float('nan'), float('nan'))
    p = x/n
    den = 1+z*z/n
    middle = (p+z*z/(2*n))/den
    half = z * np.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return float(middle-half), float(middle+half)


def _rates(dataset: pd.DataFrame) -> dict:
    n = len(dataset)
    total_any = int(dataset['has_any_label'].sum())
    total_env = int(dataset['has_environment_label'].sum())
    total_amb = int(dataset['has_ambiguous_label'].sum())
    interval_env = _wilson(total_env, n)
    interval_any = _wilson(total_any, n)
    return {
        'n': n, 'any_label_count': total_any,
        'environmental_count': total_env, 'ambiguous_count': total_amb,
        'any_label_rate': total_any/n if n else None,
        'environmental_rate': total_env/n if n else None,
        'ambiguous_rate': total_amb/n if n else None,
        'percentage_point_gap': 100*(total_any-total_env)/n if n else None,
        'any_label_wilson95': interval_any,
        'environmental_wilson95': interval_env,
    }


def _product_bootstrap_gap(snapshots: pd.DataFrame, iterations: int = 400,
                           seed: int = 17104) -> tuple[float, float]:
    """Resample product IDs to reflect repeated daily observations."""
    # Per-product counts, equivalent to cluster bootstrap for a weighted rate.
    prod = (snapshots.assign(gap=(snapshots.has_any_label &
                                 ~snapshots.has_environment_label).astype(int))
            .groupby('product_id')['gap'].agg(['sum', 'count']))
    numerator = prod['sum'].to_numpy(dtype=float)
    denominator = prod['count'].to_numpy(dtype=float)
    rng = np.random.default_rng(seed)
    outcomes = []
    n = len(numerator)
    for _ in range(iterations):
        picks = rng.integers(0, n, n)
        outcomes.append(100*numerator[picks].sum()/denominator[picks].sum())
    return tuple(float(x) for x in np.quantile(outcomes, [0.025, .975]))


def run_q4(snapshots: pd.DataFrame, figures_dir: Path,
           tables_dir: Path) -> dict:
    figures_dir.mkdir(parents=True, exist_ok=True)
    tables_dir.mkdir(parents=True, exist_ok=True)
    primary = _rates(snapshots)
    # Sensitivity to unit of analysis: last record for each product ever observed.
    per_product = (snapshots.sort_values(['data_collected_at', 'source_row_id'])
                   .drop_duplicates('product_id', keep='last'))
    alt = _rates(per_product)
    diff_ci = _product_bootstrap_gap(snapshots)
    primary.update({
        'question': 'Q4: Broad label counts versus strict environmental text',
        'sensitivity_latest_snapshot_per_product': alt,
        'percentage_point_gap_cluster_bootstrap95': diff_ci,
        'strict_environmental_terms': [
            'carbon impact', 'energy efficiency', 'forestry practices',
            'safer chemicals', 'recycled materials',
        ],
        'ambiguous_terms': ['manufacturing practices', 'sustainability certification'],
        'warning': 'Text label does not verify the underlying certification or true impact.',
    })
    groups = snapshots.groupby('product_category', sort=True)
    category_rows = []
    for category, section in groups:
        n = len(section)
        broad = int(section.has_any_label.sum())
        env = int(section.has_environment_label.sum())
        ambiguous = int(section.has_ambiguous_label.sum())
        category_rows.append({
            'category': category, 'n': n, 'any_label': broad,
            'environmental': env, 'ambiguous': ambiguous,
            'any_label_percent': 100*broad/n,
            'environmental_percent': 100*env/n,
            'difference_percentage_points': 100*(broad-env)/n,
        })
    by_cat = pd.DataFrame(category_rows).sort_values('environmental_percent')
    by_cat.to_csv(tables_dir / 'q4_category_label_rates.csv', index=False)
    class_counts = (snapshots['badge_class'].value_counts()
                    .reindex(CLASSES, fill_value=0).rename_axis('badge_class')
                    .reset_index(name='count'))
    class_counts.to_csv(tables_dir / 'q4_badge_classes.csv', index=False)
    raw_counts = (snapshots['sustainability_tags'].fillna('<<missing>>')
                  .value_counts().rename_axis('original_visible_tag')
                  .reset_index(name='count'))
    raw_counts.to_csv(tables_dir / 'q4_original_tag_counts.csv', index=False)
    examples = (snapshots.loc[snapshots.badge_class.isin(['ambiguous', 'other_label']),
                             ['product_id', 'product_category', 'sustainability_tags', 'badge_class']]
                .drop_duplicates().sort_values(['badge_class', 'product_id']).head(40))
    examples.to_csv(tables_dir / 'q4_manual_review_examples.csv', index=False)

    width = .37
    y = np.arange(len(by_cat))
    plt.figure(figsize=(11, max(5.5, len(by_cat)*.42)))
    plt.barh(y-width/2, by_cat.any_label_percent, height=width,
             label='Any non-empty label', color='#8798AF')
    plt.barh(y+width/2, by_cat.environmental_percent, height=width,
             label='Explicit environmental text', color='#328476')
    plt.yticks(y, by_cat.category)
    plt.xlabel('Share of product-day records (%)')
    plt.ylabel('Product category')
    plt.title('Q4 | Broad versus strict sustainability-label counting')
    plt.legend(loc='lower right')
    plt.grid(axis='x', alpha=.2)
    plt.tight_layout()
    plt.savefig(figures_dir/'q4_01_label_rates_by_category.png', dpi=175)
    plt.close()

    shares = pd.crosstab(snapshots.product_category, snapshots.badge_class,
                         normalize='index').reindex(columns=CLASSES, fill_value=0)*100
    shares = shares.loc[by_cat.category.tolist()]
    plt.figure(figsize=(11, max(5.5, len(shares)*.42)))
    left = np.zeros(len(shares))
    colors = ['#328476', '#C9A75B', '#A38AA8', '#D5DCE0']
    for col, color in zip(CLASSES, colors):
        plt.barh(shares.index, shares[col], left=left, label=col,
                 color=color, height=.68)
        left += shares[col].to_numpy()
    plt.xlabel('Share of product-day records (%)')
    plt.title('Q4 | What the visible badges actually say')
    plt.xlim(0, 100)
    plt.legend(loc='upper center', bbox_to_anchor=(.5,-.09), ncol=2)
    plt.tight_layout()
    plt.savefig(figures_dir/'q4_02_label_taxonomy_stacked.png', dpi=175,
                bbox_inches='tight')
    plt.close()

    top_labels = (snapshots.loc[snapshots.sustainability_tags.notna(),
                                'sustainability_tags'].value_counts().head(12)
                  .sort_values())
    plt.figure(figsize=(11, 6))
    plt.barh(top_labels.index, top_labels.values, color='#728FAB')
    plt.xlabel('Product-day observations')
    plt.title('Q4 | Most frequent visible label texts (non-empty only)')
    plt.tight_layout()
    plt.savefig(figures_dir/'q4_03_visible_labels.png', dpi=175)
    plt.close()
    return primary
