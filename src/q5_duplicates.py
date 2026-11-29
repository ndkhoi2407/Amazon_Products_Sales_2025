"""Q5 - Sensitivity of market statistics to repeated captures of products.

Two observational units are kept separate: captured listing rows and unique
product identifiers. Neither is a random sample of the Amazon marketplace.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .preprocessing import collapse_product_days


def compare_units(ready: pd.DataFrame, draws: int = 500, seed: int = 17104) -> tuple[dict, pd.DataFrame]:
    last_product = (ready.sort_values(['data_collected_at','source_row_id'],kind='mergesort')
                    .drop_duplicates('product_id',keep='last'))
    valid_rows = ready.loc[ready.discounted_price.gt(0)].copy()
    valid_products = last_product.loc[last_product.discounted_price.gt(0)].copy()
    by_id = (valid_rows.groupby('product_id')['discounted_price']
             .agg(total='sum', number='count'))
    single = valid_products.set_index('product_id')['discounted_price'].rename('price')
    cluster = by_id.join(single,how='inner')
    # For the same product set, calculate a row-weighted mean and a unique-product
    # mean. Cluster bootstrap samples products, not individual repeated rows.
    n = len(cluster)
    rng=np.random.default_rng(seed)
    total=cluster['total'].to_numpy(float)
    counts=cluster['number'].to_numpy(float)
    p=cluster['price'].to_numpy(float)
    draws_out=[]
    for _ in range(draws):
        ix=rng.integers(0,n,n)
        draws_out.append(float(total[ix].sum()/counts[ix].sum()-p[ix].mean()))
    gap=float(total.sum()/counts.sum()-p.mean())
    summary={
       'question':'Q5: Effect of repeated product captures on descriptive market statistics',
       'source_rows':int(len(ready)),
       'product_day_rows':int(len(collapse_product_days(ready))),
       'product_count':int(last_product.product_id.nunique()),
       'row_level_valid_prices':int(len(valid_rows)),
       'product_level_valid_prices':int(len(valid_products)),
       'mean_price_all_valid_rows':float(valid_rows.discounted_price.mean()),
       'mean_price_one_row_per_product':float(valid_products.discounted_price.mean()),
       'median_price_all_valid_rows':float(valid_rows.discounted_price.median()),
       'median_price_one_row_per_product':float(valid_products.discounted_price.median()),
       'mean_gap_on_common_product_set':gap,
       'cluster_bootstrap_ci95_on_common_product_set':list(map(float,np.quantile(draws_out,[.025,.975]))),
       'bootstrap_draws':draws,
       'id_fallback_caveat':'title-hash product IDs are not verified ASINs',
    }
    return summary,last_product


def run_q5(ready:pd.DataFrame, figures_dir:Path,tables_dir:Path)->dict:
    figures_dir.mkdir(parents=True,exist_ok=True)
    tables_dir.mkdir(parents=True,exist_ok=True)
    result,last_product=compare_units(ready)
    row=ready.loc[ready.discounted_price.gt(0)]
    unique=last_product.loc[last_product.discounted_price.gt(0)]
    # Equal-weight normalized bins: display distribution rather than sample count.
    clip=float(np.nanquantile(np.r_[row.discounted_price.values,unique.discounted_price.values],.99))
    fig,ax=plt.subplots(figsize=(9,5))
    bins=np.linspace(0,clip,45)
    ax.hist(row.discounted_price.clip(upper=clip),bins=bins,density=True,alpha=.53,label='Capture rows',color='#277da1')
    ax.hist(unique.discounted_price.clip(upper=clip),bins=bins,density=True,alpha=.53,label='Unique products (last)',color='#f4a261')
    ax.set(xlabel='Discounted price (USD, upper 1% clipped)',ylabel='Normalized density',title='Q5 | Price distributions depend on the unit of observation')
    ax.legend();fig.tight_layout();fig.savefig(figures_dir/'q5_01_price_distribution.png',dpi=160);plt.close(fig)
    rshare=row.product_category.value_counts(normalize=True)
    ushare=unique.product_category.value_counts(normalize=True)
    compared=(pd.concat([rshare.rename('capture_rows'),ushare.rename('unique_products')],axis=1)
              .fillna(0).sort_values('capture_rows',ascending=False))
    compared.to_csv(tables_dir/'q5_category_shares.csv')
    compared[['capture_rows','unique_products']].mul(100).plot.bar(figsize=(10,5),width=.82,color=['#277da1','#f4a261'])
    plt.title('Q5 | Category shares: captured rows vs distinct products')
    plt.ylabel('Share of priced observations (%)');plt.xlabel('Product category');plt.xticks(rotation=55,ha='right')
    plt.tight_layout();plt.savefig(figures_dir/'q5_02_category_shares.png',dpi=160);plt.close()
    pd.DataFrame({'unit':['capture_rows','unique_products'],
                  'n':[len(row),len(unique)],
                  'mean_price':[result['mean_price_all_valid_rows'],result['mean_price_one_row_per_product']],
                  'median_price':[result['median_price_all_valid_rows'],result['median_price_one_row_per_product']]}
                 ).to_csv(tables_dir/'q5_market_summary.csv',index=False)
    return result
