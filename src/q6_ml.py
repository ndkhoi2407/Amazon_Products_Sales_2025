"""Q6 - Coupon-availability prediction with product-group-safe evaluation.

Educational classification workflow. Feature filtering, text vectorization and
imputation are fit INSIDE each training fold via scikit-learn pipelines.
"""
from __future__ import annotations
import json
from pathlib import Path
from importlib.metadata import version as package_version
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, precision_recall_curve,
                             classification_report, confusion_matrix,
                             f1_score, balanced_accuracy_score)
from sklearn.model_selection import GroupShuffleSplit, StratifiedGroupKFold, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

FEATURES = ['product_title','product_category','is_sponsored','product_rating','total_reviews']
EXCLUDED = ['has_coupon','discount_percentage','discounted_price','original_price',
            'purchased_last_month','product_id','product_page_url','data_collected_at',
            'delivery_date','is_best_seller','sustainability_tags','buy_box_availability']


def prepare_ml_data(ready:pd.DataFrame)->tuple[pd.DataFrame,pd.Series,pd.Series,pd.DataFrame]:
    # One row per product before splitting, with provenance retained separately.
    latest=(ready.sort_values(['data_collected_at','source_row_id'],kind='mergesort')
              .drop_duplicates('product_id',keep='last').reset_index(drop=True))
    target_text=latest['has_coupon'].fillna('No Coupon').astype(str).str.strip()
    target=target_text.str.contains('coupon',case=False,regex=False) & ~target_text.str.fullmatch('No Coupon',case=False)
    X=latest[FEATURES].copy()
    X['product_title']=X['product_title'].fillna('').astype(str)
    for col in ['product_category','is_sponsored']:
        X[col]=X[col].fillna('Unknown').astype(str)
    return X,target.astype(int),latest['product_id'].astype(str),latest


def make_preprocessor()->ColumnTransformer:
    return ColumnTransformer([
        ('title',TfidfVectorizer(max_features=800,min_df=3,ngram_range=(1,2),stop_words='english'),'product_title'),
        ('category',Pipeline([('fill',SimpleImputer(strategy='most_frequent')),
                             ('encode',OneHotEncoder(handle_unknown='ignore'))]),['product_category','is_sponsored']),
        ('numeric',Pipeline([('fill',SimpleImputer(strategy='median')),
                            ('scale',StandardScaler(with_mean=False))]),['product_rating','total_reviews']),
    ],sparse_threshold=.9)


def select_group_split(X:pd.DataFrame,y:pd.Series,groups:pd.Series,seed:int=17104):
    # Hold out complete products. Candidate search is defined BEFORE fitting.
    splitter=GroupShuffleSplit(n_splits=12,test_size=.2,random_state=seed)
    for train_index,test_index in splitter.split(X,y,groups):
        if int(y.iloc[test_index].sum())>=10 and int(y.iloc[train_index].sum())>=30:
            return train_index,test_index
    raise ValueError('Insufficient positive products for group-safe holdout split.')


def _metrics(y,prob):
    pred=(np.asarray(prob)>=.5).astype(int)
    return {'average_precision':float(average_precision_score(y,prob)),
            'f1_at_threshold_0_5':float(f1_score(y,pred,zero_division=0)),
            'balanced_accuracy_at_0_5':float(balanced_accuracy_score(y,pred)),
            'confusion_matrix_0_5':confusion_matrix(y,pred,labels=[0,1]).tolist(),
            'positive_prediction_count':int(pred.sum())}


def run_q6(ready:pd.DataFrame,figures_dir:Path,tables_dir:Path)->dict:
    figures_dir.mkdir(parents=True,exist_ok=True);tables_dir.mkdir(parents=True,exist_ok=True)
    X,y,groups,latest=prepare_ml_data(ready)
    tr,te=select_group_split(X,y,groups)
    Xtr,Xte=X.iloc[tr],X.iloc[te];ytr,yte=y.iloc[tr],y.iloc[te]
    gtr,gte=groups.iloc[tr],groups.iloc[te]
    if set(gtr).intersection(set(gte)):
        raise AssertionError('product_id appears in both training and test')
    cv=StratifiedGroupKFold(n_splits=3,shuffle=True,random_state=17104)
    # Any preprocessing happens inside pipelines / each CV fold.
    models={
       'LogisticRegression':(LogisticRegression(max_iter=650,class_weight='balanced',random_state=17104),{'model__C':[.2,1.]}),
       'RandomForest':(RandomForestClassifier(n_estimators=55,min_samples_leaf=4,
                              class_weight='balanced_subsample',random_state=17104,n_jobs=1),{'model__max_depth':[8,14]}),
    }
    searches={}; selection=[]
    for name,(estimator,grid) in models.items():
        pipe=Pipeline([('transform',make_preprocessor()),('model',estimator)])
        search=GridSearchCV(pipe,grid,cv=cv,scoring='average_precision',n_jobs=1,refit=True,verbose=0)
        search.fit(Xtr,ytr,groups=gtr)
        searches[name]=search
        selection.append({'model':name,'cv_ap':float(search.best_score_), 'parameters':search.best_params_})
    # Choose a model based solely on training-fold CV, never on holdout labels.
    selected=max(selection,key=lambda record:record['cv_ap'])['model']
    baseline=DummyClassifier(strategy='prior').fit(Xtr,ytr)
    candidates={'Majority/Prior baseline':baseline,**{name:search.best_estimator_ for name,search in searches.items()}}
    # Evaluation below is the SINGLE test-set evaluation, after finalizing tuning.
    results={};predictions=[]
    fig,ax=plt.subplots(figsize=(7.5,5.5))
    for name,model in candidates.items():
        prob=model.predict_proba(Xte)[:,1]
        results[name]=_metrics(yte,prob)
        precision,recall,_=precision_recall_curve(yte,prob)
        ax.plot(recall,precision,label=f'{name} | AP={results[name]["average_precision"]:.3f}',linewidth=2)
        for i,pr in enumerate(prob):predictions.append({'model':name,'product_id':gte.iloc[i],
                                  'actual_coupon':int(yte.iloc[i]),'coupon_probability':float(pr),
                                  'predicted_coupon_0_5':int(pr>=.5)})
    ax.axhline(float(yte.mean()),linestyle='--',color='grey',alpha=.7,label='Test prevalence')
    ax.set(xlabel='Recall',ylabel='Precision',title='Q6 | Test precision–recall (product-group holdout)')
    ax.legend(loc='upper right',fontsize=8);fig.tight_layout()
    fig.savefig(figures_dir/'q6_01_precision_recall.png',dpi=160);plt.close(fig)
    # Fixed review budgets support a concrete decision: how many candidate
    # listings to inspect to find actual coupons? These K values are reporting
    # conventions, not parameters chosen by optimizing test-set labels.
    ranking=[]
    review_budgets=[50,100,200]
    for name,model in candidates.items():
        prob=model.predict_proba(Xte)[:,1]
        for k in review_budgets:
            idx=np.argsort(-prob,kind='stable')[:k]
            hits=int(yte.iloc[idx].sum())
            ranking.append({'model':name,'review_budget':k,'found_coupons':hits,
                            'precision_at_k':hits/k,'recall_at_k':hits/int(yte.sum()),
                            'lift_vs_prevalence':(hits/k)/float(yte.mean())})
    pd.DataFrame(ranking).to_csv(tables_dir/'q6_review_budget.csv',index=False)
    chart=pd.DataFrame(ranking).pivot(index='review_budget',columns='model',values='found_coupons')
    fig,ax=plt.subplots(figsize=(8.5,5.2))
    chart.plot.bar(ax=ax,width=.72)
    ax.set(xlabel='Number of listings reviewed (highest predicted score first)',
           ylabel='Real coupon listings recovered (of 40 in test)',
           title='Q6 | Coupon discovery under fixed review budgets')
    ax.legend(title='Ranking model',fontsize=8)
    ax.grid(axis='y',alpha=.2);fig.tight_layout()
    fig.savefig(figures_dir/'q6_03_coupon_discovery_topk.png',dpi=160);plt.close(fig)
    selected_probs=candidates[selected].predict_proba(Xte)[:,1]
    cm=confusion_matrix(yte,(selected_probs>=.5).astype(int),labels=[0,1])
    fig,ax=plt.subplots(figsize=(5.5,4.5));im=ax.imshow(cm,cmap='Blues')
    ax.set(xticks=[0,1],xticklabels=['No','Yes'],yticks=[0,1],yticklabels=['No','Yes'],
           xlabel='Predicted coupon',ylabel='Actual coupon',title=f'Q6 | {selected} @ 0.5 threshold')
    for i in range(2):
        for j in range(2):ax.text(j,i,str(cm[i,j]),ha='center',va='center',color='black')
    fig.colorbar(im,ax=ax);fig.tight_layout();fig.savefig(figures_dir/'q6_02_confusion_matrix.png',dpi=160);plt.close(fig)
    pd.DataFrame(selection).to_csv(tables_dir/'q6_cv_model_selection.csv',index=False)
    pd.DataFrame(predictions).to_csv(tables_dir/'q6_test_predictions.csv',index=False)
    # Interpretation on held-out ORIGINAL INPUT columns; no leaking test into fit.
    permutation=permutation_importance(candidates[selected],Xte,yte,scoring='average_precision',
                                        n_repeats=3,random_state=17104,n_jobs=1)
    importance=pd.DataFrame({'feature':FEATURES,'mean_ap_drop':permutation.importances_mean,
                             'std_ap_drop':permutation.importances_std}).sort_values('mean_ap_drop',ascending=False)
    importance.to_csv(tables_dir/'q6_feature_importance.csv',index=False)
    # Show error concentration by category, not only one aggregate AP score.
    detail=latest.iloc[te][['product_id','product_title','product_category']].copy()
    detail['actual_coupon']=yte.to_numpy()
    detail['predicted_coupon']=(selected_probs>=.5).astype(int)
    detail['probability']=selected_probs
    detail['error_kind']=np.select([(detail.actual_coupon.eq(1)&detail.predicted_coupon.eq(0)),
                                    (detail.actual_coupon.eq(0)&detail.predicted_coupon.eq(1))],
                                   ['false_negative','false_positive'],default='correct')
    subgroup=(detail.groupby('product_category')['error_kind']
              .agg(n='count',errors=lambda s:int(s.ne('correct').sum())))
    subgroup['error_rate']=subgroup['errors']/subgroup['n']
    subgroup.to_csv(tables_dir/'q6_error_by_category.csv')
    detail.loc[detail.error_kind.ne('correct')].head(30).to_csv(tables_dir/'q6_error_examples.csv',index=False)
    summary={'question':'Q6: Predict coupon presence from pre-coupon listing attributes',
             'unique_products':int(len(X)),'coupon_products':int(y.sum()),
             'train_products':len(tr),'test_products':len(te),
             'train_coupon_count':int(ytr.sum()),'test_coupon_count':int(yte.sum()),
             'groups_overlap':0,'cv_criterion':'average_precision',
             'selection_based_on_train_cv':selection,'selected_model':selected,
             'held_out_test_metrics':results,
             'fixed_classification_threshold':.5,
             'review_budget_results':ranking,
             'software':{'scikit_learn':package_version('scikit-learn'),'numpy':package_version('numpy'),'pandas':package_version('pandas')},
             'features_used':FEATURES,'excluded_potential_leakage_columns':EXCLUDED,
             'caution':'Product-group split. Dataset is observational and labels are rare; scores may not generalize to all Amazon listings.'}
    return summary
