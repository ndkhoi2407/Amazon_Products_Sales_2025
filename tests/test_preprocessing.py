import unittest
import pandas as pd
from src.preprocessing import (
    build_analysis_ready, classify_badge, collapse_product_days,
    product_identifier,
)


class PreprocessingTests(unittest.TestCase):
    def test_asin_from_ad_click_url(self):
        key, origin = product_identifier(
            'https://www.amazon.com/sspa/click?url=%2FExample%2Fdp%2FB0ABC12345%2Fref%3Dxx',
            'Example')
        self.assertEqual((key, origin), ('B0ABC12345', 'asin'))

    def test_fallback_is_stable(self):
        self.assertEqual(product_identifier(None, ' Fancy  Item ')[0],
                         product_identifier('', 'fancy item')[0])

    def test_badge_labels_conservative(self):
        self.assertEqual(classify_badge(None), 'no_badge')
        self.assertEqual(classify_badge('Energy efficiency +1 more'), 'environmental')
        self.assertEqual(classify_badge('Works with Alexa'), 'other_label')
        self.assertEqual(classify_badge('Manufacturing practices'), 'ambiguous')

    def test_no_drop_and_snapshot_rule(self):
        from src.preprocessing import EXPECTED_CLEAN_COLUMNS
        source = pd.DataFrame([{col: None for col in EXPECTED_CLEAN_COLUMNS}
                               for _ in range(3)])
        source['product_title'] = ['Alpha', 'Alpha', 'Beta']
        source['data_collected_at'] = ['2025-08-21 08:00:00',
                                       '2025-08-21 09:00:00',
                                       '2025-08-21 11:00:00']
        source['discounted_price'] = [10, 20, None]
        source['delivery_date'] = ['2025-08-23', '2025-08-25', None]
        prepared = build_analysis_ready(source)
        self.assertEqual(len(prepared), 3)
        self.assertTrue(pd.isna(prepared.loc[2, 'discounted_price']))
        subset = collapse_product_days(prepared)
        self.assertEqual(len(subset), 2)
        self.assertEqual(float(subset.loc[subset.product_title.eq('Alpha'),
                                      'discounted_price'].iloc[0]), 20.0)
        self.assertEqual(float(subset.loc[subset.product_title.eq('Alpha'),
                                      'delivery_days'].iloc[0]), 4.0)


if __name__ == '__main__':
    unittest.main()
