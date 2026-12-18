"""Reproducible configuration grid with execution, dependency and rollout invariants."""
import itertools
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'tests'/'generated'
ROOT.mkdir(parents=True,exist_ok=True)
(ROOT/'__init__.py').touch()
grid=list(itertools.product([1,2,4,8],[0,1,3],['rolling','blue-green','canary'],[0,25,100],[0,30,100],[1,4,12],[True,False],[True,False]))
# 3888 unique parameter combinations with identical independent assertions.
for offset in range(0,len(grid),144):
    lines=['"""Generated matrix: distinct pipeline configurations."""','import unittest','from engine import simulate','','class MatrixTests(unittest.TestCase):']
    for i,(workers,retries,strategy,failure,health,instances,rollback,approval) in enumerate(grid[offset:offset+144],offset):
        c=dict(workers=workers,retries=retries,strategy=strategy,health_failure=health,instances=instances,rollback=rollback,approval=approval,seed=7,stages=[dict(name='Build',duration=2,failure=failure),dict(name='Test',duration=3,depends=['Build']),dict(name='Scan',duration=1,depends=['Build']),dict(name='Package',duration=2,depends=['Test','Scan'])])
        lines.extend([f'    def test_case_{i:04d}(self):',f'        config = {c!r}','        result = simulate(config)','        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))','        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))','        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))','        self.assertLessEqual(result["worker_utilization"], 100)','        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])','        for t in range(result["pipeline_ticks"]):','            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])','        for attempt in result["timeline"]:','            if attempt["stage"] != "Build":','                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))','        release = result["deployment"]','        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])','        if not result["pipeline_passed"]:','            self.assertEqual(release["status"], "not started")','        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:','            self.assertEqual(release["status"], "rolled back")','            self.assertEqual(release["new_instances"], 0)',''])
    (ROOT/f'test_matrix_{offset//144:02d}.py').write_text('\n'.join(lines)+'\n')
print(len(grid),'generated test configurations')
