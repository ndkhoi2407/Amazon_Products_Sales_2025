import unittest
import numpy as np
import pandas as pd
from src.q3_delivery import build_price_strata, summarize_price_effect
from src.q4_badges import _rates, _wilson


class AnalyticTests(unittest.TestCase):
    def test_q3_within_day_assignment(self):
        day = pd.Timestamp('2025-08-21')
        mock = pd.DataFrame({
            'product_category': ['Laptops']*60,
            'capture_date': ['2025-08-21']*60,
            'discounted_price': np.arange(1, 61, dtype=float),
            'delivery_days': np.repeat([7., 9., 12.], 20),
        })
        assigned, cells = build_price_strata(mock)
        self.assertEqual(len(assigned), 60)
        self.assertEqual(len(cells), 1)
        self.assertAlmostEqual(cells.iloc[0].high_minus_low_days, 5.0)
        stat = summarize_price_effect(cells, bootstrap_draws=50)
        self.assertAlmostEqual(stat['difference_high_minus_low_days'], 5.0)

    def test_q4_broad_not_equal_green(self):
        df = pd.DataFrame({
            'has_any_label': [True, True, False, True],
            'has_environment_label': [True, False, False, False],
            'has_ambiguous_label': [False, False, False, True],
        })
        stat = _rates(df)
        self.assertEqual(stat['any_label_count'], 3)
        self.assertEqual(stat['environmental_count'], 1)
        self.assertEqual(stat['percentage_point_gap'], 50.)
        self.assertTrue(0 <= _wilson(1, 4)[0] <= _wilson(1, 4)[1] <= 1)


if __name__ == '__main__':
    unittest.main()
