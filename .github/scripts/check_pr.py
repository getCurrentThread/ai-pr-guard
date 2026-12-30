"""Check the required parts of a pull request body, given in the environment variable PR_BODY."""
import os
import re
import sys

REQUIRED = {
    "read": "I read every changed line",
    "ran": "I ran the checks myself",
    "dup": "I looked for duplicates",
}


def checked(body, gate):
    return re.search(rf"^\s*[-*] \[[xX]\].*<!-- gate:{gate} -->", body, re.M) is not None


def problems(body):
    body = (body or "").replace("\r\n", "\n")
    found = [f"Not ticked: {label}" for gate, label in REQUIRED.items() if not checked(body, gate)]
    if checked(body, "ai-no") == checked(body, "ai-yes"):
        found.append("Use of AI: tick exactly one box")
    section = re.search(r"^## .*<!-- gate:validation -->[^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    text = re.sub(r"<!--.*?-->", "", section.group(1), flags=re.S).strip() if section else ""
    if not text:
        found.append("The Validation section is empty")
    return found


if __name__ == "__main__":
    result = problems(os.environ.get("PR_BODY"))
    for item in result:
        print(f"::error::{item}")
    if result:
        sys.exit(1)
    print("Every required part of the pull request body is filled in.")
