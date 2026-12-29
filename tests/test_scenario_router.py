import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from scenario_router import assess,report
class ScenarioTests(unittest.TestCase):
 def test_unknown_device(self):self.assertIn('RB-001',assess('An unknown device appeared on my network')['recommended_runbooks'])
 def test_camera(self):self.assertIn('RB-006',assess('Camera has a suspicious login')['recommended_runbooks'])
 def test_traffic(self):self.assertIn('RB-005',assess('Unexpected outbound traffic from IoT device')['recommended_runbooks'])
 def test_ambiguous(self):
  x=assess('My smart device seems odd');self.assertEqual(x['classification'],['unclassified']);self.assertEqual(x['recommended_runbooks'],[])
 def test_human_gate(self):
  x=assess('Garage unexpectedly opened');self.assertTrue(x['human_review_required']);self.assertFalse(x['consequential_actions_permitted']);self.assertEqual(x['approval_status'],'pending_human_review')
 def test_multi_match(self):
  x=assess('Unknown device and unusual network activity');self.assertIn('RB-001',x['recommended_runbooks']);self.assertIn('RB-005',x['recommended_runbooks'])
 def test_invalid(self):
  with self.assertRaises(ValueError):assess('  ')
 def test_report(self):
  r=report('Camera suspicious login');self.assertIsNone(r['review_decision']);self.assertFalse(r['assessment']['ai_inference_used'])
if __name__=='__main__':unittest.main()
