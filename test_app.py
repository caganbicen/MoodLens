import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import app
import pandas as pd


class AnalysisTests(unittest.TestCase):
    def test_empty(self):
        with self.assertRaisesRegex(ValueError, "metin gir"):
            app.analyze([" "])

    @patch.object(app, "KEY", "dummy")
    @patch("app.requests.post")
    @patch("app.time.sleep")
    def test_errors(self, sleep, post):
        for status, label in [(429, "429"), (403, "anahtar"), (400, "anahtar"),
                              (200, "boş"), (503, "503")]:
            with self.subTest(status=status):
                post.return_value.status_code = status
                post.return_value.text = "API_KEY_INVALID"
                post.return_value.json.return_value = {"candidates": []}
                with self.assertRaisesRegex(ValueError, label):
                    app.analyze(["örnek"])
                self.assertEqual(post.call_count, 3 if status == 503 else 1)
                post.reset_mock()

    @patch("app.time.sleep")
    @patch("app.requests.post")
    def test_retry(self, post, sleep):
        ok = Mock(status_code=200)
        post.side_effect = [Mock(status_code=503), Mock(status_code=503), ok]
        self.assertIs(app.send_request("test", {}, False), ok)
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [1, 2])
        post.side_effect = [app.requests.Timeout(), ok]
        self.assertIs(app.send_request("test", {}, False), ok)
        post.side_effect = [app.requests.Timeout()]
        with self.assertRaisesRegex(ValueError, "zaman aşımı"):
            app.send_request("test", {}, True)

    def test_tie(self):
        item = {"id": 0, "puan": {"Heyecan": 50, "Kaygı": 50}, "emin": True, "neden": "Eşit"}
        self.assertEqual(app.parse_result(item, 0, "test")["Güven"], "Emin değil")
        item["puan"]["Kaygı"] = 10
        with self.assertRaises(ValueError):
            app.parse_result(item, 0, "test")

    @patch.object(app, "KEY", "dummy")
    @patch("app.requests.post")
    def test_files(self, post):
        data = pd.read_csv(app.ROOT / "data/test.csv")
        items = [{"id": i, "puan": {"Nötr": 100}, "emin": False, "neden": "Deneme"}
                 for i in range(len(data))]
        post.return_value.status_code = 200
        parts = [{"text": json.dumps(items)}]
        post.return_value.json.return_value = {"candidates": [{"content": {"parts": parts}}]}
        with tempfile.TemporaryDirectory() as folder, patch.object(app, "ROOT", Path(folder)):
            results, metrics, summary = app.evaluate(data)
            self.assertEqual(len(results), 18)
            self.assertEqual(len(list((app.ROOT / "outputs").iterdir())), 3)
            self.assertAlmostEqual(metrics.loc["macro avg", "recall"], 1/9, places=3)
            self.assertNotIn("Beklenen", str(post.call_args.kwargs["json"]))

    @patch("app.analyze")
    def test_history(self, analyze):
        row = {"Metin": "abc", "Model": app.MODEL}
        self.assertEqual(app.analyze_single(" abc ", [row]), (row, True))
        analyze.assert_not_called()
        analyze.return_value = [row]
        self.assertEqual(app.analyze_single("abc", []), (row, False))
        analyze.assert_called_once_with(["abc"])
