import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
from check_pr import problems  # noqa: E402

TEMPLATE = (ROOT / ".github" / "pull_request_template.md").read_text(encoding="utf-8")


def fill(*gates, validation="`make test`: 12 passed"):
    lines = [
        line.replace("[ ]", "[x]") if any(f"gate:{g} " in line for g in gates) else line
        for line in TEMPLATE.splitlines()
    ]
    return "\n".join(lines) + "\n" + validation


class CheckPr(unittest.TestCase):
    def test_filled(self):
        self.assertEqual(problems(fill("ai-yes", "read", "ran", "dup")), [])

    def test_crlf(self):
        self.assertEqual(problems(fill("ai-no", "read", "ran", "dup").replace("\n", "\r\n")), [])

    def test_untouched_template(self):
        self.assertEqual(len(problems(TEMPLATE)), 5)

    def test_no_body(self):
        self.assertEqual(len(problems(None)), 5)

    def test_missing_read(self):
        self.assertEqual(len(problems(fill("ai-yes", "ran", "dup"))), 1)

    def test_both_ai_boxes(self):
        self.assertEqual(len(problems(fill("ai-yes", "ai-no", "read", "ran", "dup"))), 1)

    def test_empty_validation(self):
        self.assertEqual(len(problems(fill("ai-yes", "read", "ran", "dup", validation=""))), 1)


if __name__ == "__main__":
    unittest.main()
