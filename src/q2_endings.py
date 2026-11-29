"""Q2 - Listing-price cent-ending patterns, controlling for price tier.

A .99 / .95 / .00 pattern is a formatting characteristic, not proof of seller
intent or any influence on purchases.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency


def add_endings(ready:pd.DataFrame)->pd.DataFrame:
    # One last capture per product; prevents repeat crawls inflating percentages.
    df=(ready.sort_values(['data_collected_at','source_row_id'],kind='mergesort')
        .drop_duplicates('product_id',keep='last').copy())
    df=df.loc[df.discounted_price.gt(0) & df.product_category.notna()].copy()
    cents=(np.rint(df.discounted_price*100).astype('int64')%100)
    df['cent_ending']=np.select([cents.eq(99),cents.eq(95),cents.eq(0)],['.99','.95','.00'],default='Other')
    # Quartiles based on the unique-product price distribution.
    df['price_tier']=pd.qcut(df.discounted_price,4,duplicates='drop').astype(str)
    return df


def run_q2(ready:pd.DataFrame,figures_dir:Path,tables_dir:Path)->dict:
    figures_dir.mkdir(parents=True,exist_ok=True);tables_dir.mkdir(parents=True,exist_ok=True)
    df=add_endings(ready)
    table=pd.crosstab(df.product_category,df.cent_ending)
    for col in ['.99','.95','.00','Other']:
        if col not in table.columns:table[col]=0
    table=table[['.99','.95','.00','Other']]
    table.to_csv(tables_dir/'q2_category_ending_counts.csv')
    chi2,p,dof,_=chi2_contingency(table)
    by_tier=(pd.crosstab(df.price_tier,df.cent_ending,normalize='index')
             .reindex(columns=['.99','.95','.00','Other'],fill_value=0)*100)
    by_tier.to_csv(tables_dir/'q2_price_tier_ending_rates.csv')
    within_tier=[]
    for tier,group in df.groupby('price_tier'):
        contingency=pd.crosstab(group.product_category,group.cent_ending)
        if min(contingency.shape)>=2:
            stat,pval,_,_=chi2_contingency(contingency)
            within_tier.append({'tier':tier,'n':len(group),'chi_square':stat,'p_value':pval})
    pd.DataFrame(within_tier).to_csv(tables_dir/'q2_within_tier_tests.csv',index=False)
    order=by_tier.index.tolist()
    fig,ax=plt.subplots(figsize=(10,5));bottom=np.zeros(len(order))
    for name,color in [('.99','#457b9d'),('.95','#e9c46a'),('.00','#2a9d8f'),('Other','#c7cedb')]:
        v=by_tier[name].to_numpy()
        ax.bar(order,v,bottom=bottom,label=name,color=color)
        bottom+=v
    ax.set(xlabel='Price quartiles (USD)',ylabel='Share of product prices (%)',title='Q2 | Cent endings within price tiers')
    ax.tick_params(axis='x',rotation=18);ax.legend(title='Cents');fig.tight_layout()
    fig.savefig(figures_dir/'q2_01_price_tier_endings.png',dpi=160);plt.close(fig)
    plot=(table.div(table.sum(axis=1),axis=0)*100).sort_values('.99',ascending=False)
    fig,ax=plt.subplots(figsize=(10,6));ax.barh(plot.index,plot['.99'],color='#457b9d')
    ax.invert_yaxis();ax.set(xlabel='Share ending in .99 (%)',title='Q2 | .99 prices by product category')
    fig.tight_layout();fig.savefig(figures_dir/'q2_02_category_99.png',dpi=160);plt.close(fig)
    summary={'question':'Q2: Do cents-ending patterns differ by category after considering price tier?',
             'eligible_unique_products':len(df),'cent_ending_counts':{k:int(v) for k,v in df.cent_ending.value_counts().items()},
             'chi_square_category_ending':float(chi2),'chi_square_p':float(p),'dof':int(dof),
             'within_tier_tests':within_tier,
             'caution':'No inference about seller intention or causal conversion outcomes.'}
    return summary
