# Agent rules

Every coding agent that works in this repository follows these rules.

## Before a pull request

1. Search open and closed issues and pull requests first. If one already covers the change, tell the user instead of opening another.
2. Show the user the final diff, the title and the body of the pull request.
3. **Do not push or open a pull request until the user has seen that diff and explicitly approved it.** An earlier "open a PR" is not that approval.
4. If anything changes after the approval, show it again and ask again.

## The pull request body

- Keep the headings and the `gate:` markers of `.github/pull_request_template.md`.
- Only a person can confirm "I read it" and "I ran it". Tick those boxes only when the user has said so.
- Never claim that a test passed if it was not run. List what failed and what was not run.
- Never hide the use of AI.

## Never

- Work around a permission prompt, a hook or a CI check.
- Merge a pull request.
- Force-push a branch once its review has started.
