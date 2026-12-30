import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
from check_pr import problems  # noqa: E402

TEMPLATES = [
    (ROOT / ".github" / name).read_text(encoding="utf-8")
    for name in ("pull_request_template.md", "pull_request_template.ko.md")
]


def fill(template, *gates, validation="`make test`: 12 passed"):
    lines = [
        line.replace("[ ]", "[x]") if any(f"gate:{g} " in line for g in gates) else line
        for line in template.splitlines()
    ]
    return "\n".join(lines) + "\n" + validation


class CheckPr(unittest.TestCase):
    def expect(self, count, *gates, **kwargs):
        for template in TEMPLATES:
            with self.subTest(template=template[:40]):
                body = fill(template, *gates, **kwargs)
                self.assertEqual(len(problems(body)), count)
                self.assertEqual(len(problems(body.replace("\n", "\r\n"))), count)

    def test_filled(self):
        self.expect(0, "ai-yes", "read", "ran", "dup")
        self.expect(0, "ai-no", "read", "ran", "dup")

    def test_untouched_template(self):
        self.expect(5, validation="")

    def test_no_body(self):
        self.assertEqual(len(problems(None)), 5)

    def test_missing_read(self):
        self.expect(1, "ai-yes", "ran", "dup")

    def test_both_ai_boxes(self):
        self.expect(1, "ai-yes", "ai-no", "read", "ran", "dup")

    def test_empty_validation(self):
        self.expect(1, "ai-yes", "read", "ran", "dup", validation="")


if __name__ == "__main__":
    unittest.main()
