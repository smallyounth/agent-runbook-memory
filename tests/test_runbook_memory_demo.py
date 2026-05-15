import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from runbook_memory_demo import build_runbook, last_k_memory, runbook_memory, tokenize


class RunbookMemoryDemoTests(unittest.TestCase):
    def setUp(self):
        self.trajectory = [
            {"id": "e01", "day": 1, "type": "preference", "text": "README 默认使用中文，英文术语必须解释。"},
            {"id": "e02", "day": 2, "type": "recent_noise", "text": "无关近期日志。"},
            {"id": "e03", "day": 3, "type": "recent_noise", "text": "另一个无关近期日志。"},
        ]
        self.question = {
            "question": "README 默认语言和英文术语规则是什么？",
            "required_fields": ["中文", "英文术语", "解释"],
            "query_terms": ["README", "中文", "英文术语"],
        }

    def test_tokenize_handles_chinese_and_latin(self):
        tokens = tokenize("README 默认使用中文")
        self.assertIn("readme", tokens)
        self.assertIn("中文", tokens)

    def test_runbook_memory_beats_recent_log_baseline(self):
        runbook = build_runbook(self.trajectory)
        baseline = last_k_memory(self.question, self.trajectory, k=2)
        runbook_result = runbook_memory(self.question, runbook)
        self.assertFalse(baseline["correct"])
        self.assertTrue(runbook_result["correct"])


if __name__ == "__main__":
    unittest.main()

