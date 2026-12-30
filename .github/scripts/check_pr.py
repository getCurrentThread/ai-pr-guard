"""PR 본문의 필수 항목을 검사한다. 본문은 환경 변수 PR_BODY로 받는다."""
import os
import re
import sys

REQUIRED = {
    "read": "바뀐 줄을 모두 직접 읽었다는 확인",
    "ran": "검사를 직접 실행했다는 확인",
    "dup": "중복 이슈와 PR 확인",
}


def checked(body, gate):
    return re.search(rf"^\s*[-*] \[[xX]\].*<!-- gate:{gate} -->", body, re.M) is not None


def problems(body):
    body = (body or "").replace("\r\n", "\n")
    found = [f"체크되지 않음: {label}" for gate, label in REQUIRED.items() if not checked(body, gate)]
    if checked(body, "ai-no") == checked(body, "ai-yes"):
        found.append("AI 사용 여부는 하나만 체크해야 합니다")
    section = re.search(r"^## .*<!-- gate:validation -->[^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    text = re.sub(r"<!--.*?-->", "", section.group(1), flags=re.S).strip() if section else ""
    if not text:
        found.append("검증 항목이 비어 있습니다")
    return found


if __name__ == "__main__":
    result = problems(os.environ.get("PR_BODY"))
    for item in result:
        print(f"::error::{item}")
    if result:
        sys.exit(1)
    print("PR 본문의 필수 항목이 모두 채워졌습니다.")
