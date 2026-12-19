import subprocess
import sys
import unittest
from pathlib import Path


CLI = Path(__file__).resolve().parents[1] / "cli.py"


class TestCartCLI(unittest.TestCase):
    def test_invalid_add_keeps_cart_and_accepts_next_product(self):
        invalid_inputs = {
            "unknown SKU": ["1", "missing"],
            "non-integer quantity": ["1", "P1", "abc"],
            "zero quantity": ["1", "P1", "0"],
            "negative quantity": ["1", "P1", "-1"],
        }
        for case, invalid in invalid_inputs.items():
            with self.subTest(case=case):
                commands = ["1", "P2", "2", *invalid, "1", "P3", "1", "3", "6"]
                result = subprocess.run(
                    [sys.executable, str(CLI)],
                    input="\n".join(commands) + "\n",
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                # Two mice at 50 plus one keyboard at 80.
                self.assertIn("Subtotal: 180\n", result.stdout)
