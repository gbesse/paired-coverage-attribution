import unittest
from paired_coverage_attribution import run
fixture = {'before': [{'id': 'a', 'covered': False}, {'id': 'b', 'covered': True}], 'after': [{'id': 'a', 'covered': True}, {'id': 'c', 'covered': True}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'common': 1, 'gained': 1, 'lost': 0, 'incoming': 1, 'incoming_covered': 1, 'outgoing': 1, 'outgoing_covered': 1})
    
    def test_disjoint_sets_have_no_paired_effect(self):
        r=run({"before":[{"id":"a","covered":True}],"after":[{"id":"b","covered":False}]})
        self.assertEqual((r["common"],r["gained"],r["lost"]),(0,0,0))
