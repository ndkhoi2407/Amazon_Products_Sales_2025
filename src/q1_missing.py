"""Q1 - Pattern of missing listing prices in the published cleaned dataset.

Associations with category and capture day are descriptive, not evidence of
why the source is missing. Uncleaned counts are reported for comparison only.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency


def wilson_interval(k:int,n:int,z:float=1.95996398454)->tuple[float,float]:
    if n<=0:return np.nan,np.nan
    q=k/n; d=1+z*z/n; center=(q+z*z/(2*n))/d
    wing=z*np.sqrt(q*(1-q)/n+z*z/(4*n*n))/d
    return center-wing,center+wing


def run_q1(ready:pd.DataFrame, raw:pd.DataFrame,figures_dir:Path,tables_dir:Path)->dict:
    figures_dir.mkdir(parents=True,exist_ok=True);tables_dir.mkdir(parents=True,exist_ok=True)
    df=ready.copy()
    df['missing_price']=df['discounted_price'].isna()
    df['day_label']=df['collection_day'].dt.strftime('%Y-%m-%d').fillna('Unknown')
    by_cat=df.groupby('product_category',dropna=False).missing_price.agg(['sum','count','mean']).rename(columns={'sum':'missing','count':'rows','mean':'missing_fraction'})
    by_cat=by_cat.sort_values('missing_fraction',ascending=False)
    for name,row in by_cat.iterrows():
        lo,hi=wilson_interval(int(row['missing']),int(row['rows']))
        by_cat.loc[name,'ci95_low']=lo;by_cat.loc[name,'ci95_high']=hi
    by_cat.to_csv(tables_dir/'q1_missing_price_by_category.csv')
    cross=pd.crosstab(df.product_category,df.missing_price)
    chi2,p,dof,expected=chi2_contingency(cross)
    cramers_v=float(np.sqrt(chi2/(cross.values.sum()*min(cross.shape[0]-1,cross.shape[1]-1))))
    # Day-conditioned descriptive comparison, not a single pooled category ranking.
    mat=(df.groupby(['product_category','day_label']).missing_price.mean().unstack(fill_value=np.nan))
    mat.to_csv(tables_dir/'q1_missing_price_category_day.csv')
    fig,ax=plt.subplots(figsize=(10,6))
    y=np.arange(len(by_cat))
    vals=by_cat.missing_fraction.to_numpy()*100
    errors=np.vstack([(by_cat.missing_fraction-by_cat.ci95_low).to_numpy(),
                      (by_cat.ci95_high-by_cat.missing_fraction).to_numpy()])*100
    ax.barh(y,vals,color='#457b9d',xerr=errors,capsize=2)
    ax.set_yticks(y,by_cat.index.astype(str));ax.invert_yaxis()
    ax.set(xlabel='Missing discounted price (%) with Wilson 95% CI',title='Q1 | Missing price varies across categories')
    ax.grid(axis='x',alpha=.2);fig.tight_layout();fig.savefig(figures_dir/'q1_01_missing_by_category.png',dpi=160);plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,6));v=mat.fillna(np.nan).to_numpy(dtype=float)*100
    image=ax.imshow(v,aspect='auto',cmap='Blues',vmin=0,vmax=min(100,max(10,float(np.nanmax(v)))))
    ax.set_xticks(np.arange(len(mat.columns)),mat.columns.astype(str),rotation=45,ha='right')
    ax.set_yticks(np.arange(len(mat.index)),mat.index.astype(str))
    ax.set(title='Q1 | Missing discounted price by category and collection day',xlabel='Collection date')
    cb=fig.colorbar(image,ax=ax);cb.set_label('Missing price (%)')
    fig.tight_layout();fig.savefig(figures_dir/'q1_02_category_day_heatmap.png',dpi=160);plt.close(fig)
    # Robustness: snapshot rows are not independent. Also measure the category
    # association when each product contributes exactly its final observation.
    once=(df.sort_values(['data_collected_at','source_row_id'],kind='mergesort')
          .drop_duplicates('product_id',keep='last'))
    cross_once=pd.crosstab(once.product_category,once.missing_price)
    chi_once,p_once,_,_=chi2_contingency(cross_once)
    v_once=float(np.sqrt(chi_once/(cross_once.to_numpy().sum()*
                       min(cross_once.shape[0]-1,cross_once.shape[1]-1))))
    return {'question':'Q1: Is the published cleaned-price missingness associated with category/day?',
            'robustness_unique_products':int(len(once)),
            'robustness_missing_products':int(once.missing_price.sum()),
            'robustness_cramers_v_unique_products':v_once,
            'note_on_independence':'Chi-square on repeated rows treats correlated captures as independent; compare one-row-per-product V.', 
            'source_rows':len(df),'missing_cleaned_price_rows':int(df.missing_price.sum()),
            'missing_raw_current_price_rows':int(raw['current/discounted_price'].isna().sum()) if 'current/discounted_price' in raw else None,
            'chi_square_category_missing':float(chi2),'chi_square_p':float(p),
            'dof':int(dof),'cramers_v':cramers_v,'category_count':int(cross.shape[0]),
            'days':int(df.day_label.nunique()),
            'caution':'The cleaned file is a published derivative. Missingness pattern does not identify its mechanism.'}
