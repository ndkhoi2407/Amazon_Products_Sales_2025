"""Small independent tests for member 1/3 analytics and ML dataset rules."""
import unittest
import numpy as np
import pandas as pd
from src.q1_missing import wilson_interval
from src.q2_endings import add_endings
from src.q6_ml import prepare_ml_data,select_group_split
from src.q5_duplicates import compare_units

class GroupFeatureTests(unittest.TestCase):
    def test_wilson_is_bounded(self):
        lo,hi=wilson_interval(4,10)
        self.assertLess(lo,.4);self.assertGreater(hi,.4)

    def test_cent_suffix_and_latest_snapshot(self):
        df=pd.DataFrame({'product_id':['X','X','Y','Z'],'data_collected_at':pd.to_datetime(['2025-01-01','2025-01-02','2025-01-01','2025-01-01']),
                        'source_row_id':[0,1,2,3],'discounted_price':[3.99,5.95,7.,2.34],
                        'product_category':['Phones']*4})
        result=add_endings(df)
        self.assertEqual(len(result),3)
        self.assertEqual(result.loc[result.product_id.eq('X'),'cent_ending'].iloc[0],'.95')
        self.assertEqual(result.loc[result.product_id.eq('Y'),'cent_ending'].iloc[0],'.00')

    def test_unique_product_importance(self):
        f=pd.DataFrame({'product_id':['a','a','b','c'],'source_row_id':[0,1,2,3],
           'data_collected_at':pd.date_range('2025-01-01',periods=4),
           'discounted_price':[10.,10.,20.,30.], 'collection_day':pd.date_range('2025-01-01',periods=4),
           'product_category':['A']*4})
        metrics,_=compare_units(f,draws=40)
        self.assertEqual(metrics['source_rows'],4);self.assertEqual(metrics['product_count'],3)

    def test_group_holdout_has_no_overlap(self):
        n=600
        groups=pd.Series([f'p_{i}' for i in range(n)])
        y=pd.Series(([0]*8+[1]*2)*60)
        X=pd.DataFrame({'x':range(n)})
        tr,te=select_group_split(X,y,groups)
        self.assertTrue(set(groups.iloc[tr]).isdisjoint(set(groups.iloc[te])))

    def test_coupon_label_not_in_X(self):
        df=pd.DataFrame({'product_id':['a','b'],'source_row_id':[0,1],
         'data_collected_at':pd.to_datetime(['2025-01-01','2025-01-02']),
         'product_title':['one','two'],'product_category':['Phone','Laptop'],
         'is_sponsored':['Organic','Sponsored'],'product_rating':[4,3.5],
         'total_reviews':[10,50], 'has_coupon':['No Coupon','Save 5% with coupon']})
        X,y,group,_=prepare_ml_data(df)
        self.assertNotIn('has_coupon',X.columns)
        self.assertEqual(y.tolist(),[0,1])

if __name__=='__main__':unittest.main()
