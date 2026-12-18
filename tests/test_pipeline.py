import unittest
from engine import simulate,compare,validate,DEFAULT_STAGES

class PipelineTests(unittest.TestCase):
    def test_parallel(self):
        stages=[dict(name='A',duration=3),dict(name='B',duration=4)]
        self.assertEqual(simulate(dict(stages=stages,workers=2))['pipeline_ticks'],4)
        self.assertEqual(simulate(dict(stages=stages,workers=1))['pipeline_ticks'],7)
    def test_failure_propagation(self):
        stages=[dict(name='A',duration=1,failure=100),dict(name='B',duration=1,depends=['A'])]
        r=simulate(dict(stages=stages,retries=2))
        self.assertEqual(r['states'],{'A':'failed','B':'skipped'})
        self.assertEqual(r['attempts']['A'],3)
        self.assertEqual(r['deployment']['status'],'not started')
    def test_rollback(self):
        r=simulate(dict(stages=[dict(name='A',duration=1)],health_failure=100))
        self.assertEqual(r['deployment']['status'],'rolled back')
        self.assertEqual(r['deployment']['new_instances'],0)
    def test_manual_approval(self):
        r=simulate(dict(stages=[dict(name='A',duration=1)],approval=False))
        self.assertEqual(r['deployment']['status'],'awaiting approval')
    def test_invalid(self):
        for data in ({'workers':0},{'retries':True},{'stages':[]},{'stages':[dict(name='A',duration=1,depends=['B'])]},{'stages':[dict(name='A',duration=1,depends=['B']),dict(name='B',duration=1,depends=['A'])]}):
            with self.subTest(data=data),self.assertRaises(ValueError): validate(data)
    def test_determinism(self):
        self.assertEqual(simulate({}),simulate({}))
    def test_strategies(self):
        results=compare({'stages':[dict(name='A',duration=1)],'health_failure':0,'instances':6})
        self.assertEqual([r['result']['total_ticks'] for r in results],[7,2,3])
