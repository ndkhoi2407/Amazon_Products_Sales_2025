"""Fast, file-based checks for CSC17104 submission coherence.

Not a substitute for manual review, especially interpretation and reflections.
"""
from __future__ import annotations
import hashlib, json, unittest
from pathlib import Path
import nbformat
R=Path(__file__).resolve().parents[1]

class SubmissionIntegrity(unittest.TestCase):
 def test_original_csv_hashes_unchanged(self):
  hashes={}
  for line in (R/'data/SHA256SUMS.txt').read_text().splitlines():
   if line.strip():
    v,name=line.split(maxsplit=1);hashes[name.strip()]=v
  self.assertEqual(set(hashes),{'data/raw/amazon_products_sales_data_cleaned.csv','data/raw/amazon_products_sales_data_uncleaned.csv'})
  for name,digest in hashes.items():
   h=hashlib.sha256()
   with (R/name).open('rb') as f:
    while block:=f.read(1<<20):h.update(block)
   self.assertEqual(h.hexdigest(),digest)

 def test_six_questions_have_minimum_two_figures(self):
  for i in range(1,7):
   results=R/'outputs/tables'/f'q{i}_results.json'
   self.assertTrue(results.exists(),results)
   plots=list((R/'outputs/figures').glob(f'q{i}_*.png'))
   self.assertGreaterEqual(len(plots),2,f'Q{i} lacks 2 plots')

 def test_myst_source_contains_value_for_all_six(self):
  config=(R/'book_src/myst.yml').read_text(encoding='utf-8')
  self.assertIn('book-theme',config)
  for page in ['decision.md','summary.md']:
   source=R/'book_src'/page
   self.assertTrue(source.is_file(),source)
   body=source.read_text(encoding='utf-8').lower()
   self.assertIn('hưởng lợi',body,page)
   self.assertIn('quyết định',body,page)
  for name in ['member1_q1','member1_q2','member2_q3','member2_q4','member3_q5','member3_q6']:
   source=R/'book_src'/f'{name}.ipynb'
   self.assertTrue(source.is_file(),source)
   self.assertIn(f'file: {name}.ipynb',config)
   nb=nbformat.read(source,as_version=4)
   body=chr(10).join(c.source.lower() for c in nb.cells if c.cell_type=='markdown')
   self.assertIn('hưởng lợi',body,name)
   self.assertIn('quyết định',body,name)

 def test_machine_learning_matches_last_rerun(self):
  q=json.loads((R/'outputs/tables/q6_results.json').read_text('utf8'))
  self.assertEqual(q['groups_overlap'],0)
  self.assertEqual(q['software']['scikit_learn'],'1.8.0')
  self.assertEqual(q['selected_model'],max(q['selection_based_on_train_cv'],key=lambda x:x['cv_ap'])['model'])
  self.assertEqual(q['train_products']+q['test_products'],q['unique_products'])
  self.assertEqual(q['train_coupon_count']+q['test_coupon_count'],q['coupon_products'])
  self.assertAlmostEqual(q['held_out_test_metrics']['Majority/Prior baseline']['average_precision'],q['test_coupon_count']/q['test_products'])
  self.assertTrue((R/'outputs/tables/q6_review_budget.csv').exists())
  self.assertEqual(len(q['review_budget_results']),9)

 def test_notebook_markdown_and_executed_outputs(self):
  files=sorted((R/'notebooks').glob('*.ipynb'))
  self.assertEqual(len(files),8)
  for path in files:
   nb=nbformat.read(path,as_version=4)
   nbformat.validate(nb)
   self.assertTrue(any(c.cell_type=='code' and len(c.get('outputs',[])) for c in nb.cells),path)
  names=['member1_q1.ipynb','member1_q2.ipynb','member2_q3.ipynb','member2_q4.ipynb','member3_q5.ipynb','member3_q6.ipynb']
  for path in names:
   nb=nbformat.read(R/'notebooks'/path,as_version=4)
   body='\n'.join(c.source for c in nb.cells if c.cell_type=='markdown')
   self.assertIn('Ai quan tâm / hưởng lợi?',body,path)
   self.assertIn('Quyết định kết quả có thể hỗ trợ',body,path)

if __name__=='__main__':unittest.main()
