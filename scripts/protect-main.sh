#!/bin/sh
# 기본 브랜치 보호 규칙을 만든다: PR 필수, pr-gate 통과 필수, force push와 삭제 금지.
# 사용법: scripts/protect-main.sh OWNER/REPO [필요한 승인 수, 기본 0]
# 혼자 쓰는 저장소는 0을 쓴다. 자기 PR은 스스로 승인할 수 없다.
set -eu
repo=${1:?사용법: scripts/protect-main.sh OWNER/REPO [승인 수]}
approvals=${2:-0}
case "$approvals" in ''|*[!0-9]*) echo "승인 수는 숫자여야 합니다" >&2; exit 1 ;; esac

gh api --method POST "repos/$repo/rulesets" --input - <<JSON
{
  "name": "protect-default-branch",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": $approvals,
      "dismiss_stale_reviews_on_push": true,
      "require_code_owner_review": false,
      "require_last_push_approval": false,
      "required_review_thread_resolution": true}},
    {"type": "required_status_checks", "parameters": {
      "strict_required_status_checks_policy": false,
      "required_status_checks": [{"context": "pr-gate"}]}}
  ]
}
JSON
