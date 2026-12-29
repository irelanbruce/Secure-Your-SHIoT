import csv,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from rb001_inventory_validator import FIELDS,validate
class InventoryTests(unittest.TestCase):
 def run_case(self,rows):
  with tempfile.TemporaryDirectory() as td:
   f=Path(td)/'inventory.csv'
   with f.open('w',newline='') as out:
    w=csv.DictWriter(out,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
   return validate(f)
 def sample(self,**updates):
  row=dict.fromkeys(FIELDS,'Reviewed');row.update(asset_id='SIM-001',device_name='Demo plug',device_type='smart_plug');row.update(updates);return row
 def test_valid(self):self.assertEqual(self.run_case([self.sample()])['status'],'pass')
 def test_duplicate(self):self.assertTrue(self.run_case([self.sample(),self.sample()])['errors'])
 def test_missing_required(self):self.assertTrue(self.run_case([self.sample(device_name='')])['errors'])
 def test_unknown_needs_review(self):self.assertEqual(self.run_case([self.sample(owner_alias='Unknown')])['status'],'needs_review')
 def test_empty(self):self.assertEqual(self.run_case([])['records'],0)
 def test_sample_evidence(self):
  result=validate(Path(__file__).resolve().parents[1]/'examples/synthetic_inventory.csv')
  self.assertEqual((result['records'],len(result['needs_review']),len(result['errors'])),(3,2,0))
if __name__=='__main__':unittest.main()
