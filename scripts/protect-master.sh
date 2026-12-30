#!/bin/sh
# Protect the default branch: require a pull request and a passing pr-gate, forbid force pushes and deletion.
# Usage: scripts/protect-master.sh OWNER/REPO [required approvals, default 0]
# Keep 0 when you work alone: you cannot approve your own pull request.
set -eu
repo=${1:?usage: scripts/protect-master.sh OWNER/REPO [approvals]}
approvals=${2:-0}
case "$approvals" in ''|*[!0-9]*) echo "approvals must be a number" >&2; exit 1 ;; esac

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
