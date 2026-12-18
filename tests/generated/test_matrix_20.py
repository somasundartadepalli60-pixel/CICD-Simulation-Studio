"""Generated matrix: distinct pipeline configurations."""
import unittest
from engine import simulate

class MatrixTests(unittest.TestCase):
    def test_case_2880(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2881(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2882(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2883(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2884(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2885(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2886(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2887(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2888(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2889(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2890(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2891(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2892(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2893(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2894(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2895(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2896(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2897(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2898(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2899(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2900(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2901(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2902(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2903(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2904(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2905(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2906(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2907(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2908(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2909(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2910(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2911(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2912(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2913(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2914(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2915(self):
        config = {'workers': 4, 'retries': 3, 'strategy': 'canary', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2916(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2917(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2918(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2919(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2920(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2921(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2922(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2923(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2924(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2925(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2926(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2927(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2928(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2929(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2930(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2931(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2932(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2933(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2934(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2935(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2936(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2937(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2938(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2939(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2940(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2941(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2942(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2943(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2944(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2945(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2946(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2947(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2948(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2949(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2950(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2951(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 0}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2952(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2953(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2954(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2955(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2956(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2957(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2958(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2959(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2960(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2961(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2962(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2963(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2964(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2965(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2966(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2967(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2968(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2969(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2970(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2971(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2972(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2973(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2974(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2975(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2976(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2977(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2978(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2979(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2980(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2981(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2982(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2983(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2984(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2985(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2986(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2987(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 25}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2988(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2989(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2990(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2991(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2992(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2993(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2994(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2995(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2996(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2997(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2998(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_2999(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 0, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3000(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3001(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3002(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3003(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3004(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3005(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3006(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3007(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3008(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3009(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3010(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3011(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 30, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3012(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3013(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3014(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3015(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 1, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3016(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3017(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3018(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3019(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 4, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3020(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3021(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': True, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3022(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': True, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

    def test_case_3023(self):
        config = {'workers': 8, 'retries': 0, 'strategy': 'rolling', 'health_failure': 100, 'instances': 12, 'rollback': False, 'approval': False, 'seed': 7, 'stages': [{'name': 'Build', 'duration': 2, 'failure': 100}, {'name': 'Test', 'duration': 3, 'depends': ['Build']}, {'name': 'Scan', 'duration': 1, 'depends': ['Build']}, {'name': 'Package', 'duration': 2, 'depends': ['Test', 'Scan']}]}
        result = simulate(config)
        self.assertTrue(all(x in ("passed", "failed", "skipped") for x in result["states"].values()))
        self.assertEqual(result["pipeline_passed"], all(v == "passed" for v in result["states"].values()))
        self.assertTrue(all(0 <= n <= config["retries"] + 1 for n in result["attempts"].values()))
        self.assertLessEqual(result["worker_utilization"], 100)
        self.assertGreaterEqual(result["total_ticks"], result["pipeline_ticks"])
        for t in range(result["pipeline_ticks"]):
            self.assertLessEqual(sum(a["start"] <= t < a["end"] for a in result["timeline"]), config["workers"])
        for attempt in result["timeline"]:
            if attempt["stage"] != "Build":
                self.assertTrue(any(a["stage"] == "Build" and a["status"] == "passed" and a["end"] <= attempt["start"] for a in result["timeline"]))
        release = result["deployment"]
        self.assertEqual(release["new_instances"] + release["old_instances"], config["instances"])
        if not result["pipeline_passed"]:
            self.assertEqual(release["status"], "not started")
        if result["pipeline_passed"] and config["health_failure"] == 100 and config["approval"] and config["rollback"]:
            self.assertEqual(release["status"], "rolled back")
            self.assertEqual(release["new_instances"], 0)

