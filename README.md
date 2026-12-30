# ai-pr-guard

English | [한국어](README.ko.md)

A repository template that keeps AI coding agents from opening a pull request **before a person has checked it**.

![A change travels from the agent to you and stops. You read the diff and approve it. It then goes to GitHub as a pull request, the pr-gate check opens the barrier, and the change reaches master.](docs/overview-animated.svg)

## Three layers

| Layer | Files | What it does | Limit |
|---|---|---|---|
| 1. Rules | `AGENTS.md`, `CLAUDE.md` | Tells the agent to show you the diff and wait for your approval | An agent can miss a rule |
| 2. Permissions | `.claude/settings.json` | Asks you before a push or a new pull request, and denies merging | Claude Code only. It matches command patterns, so it can be bypassed |
| 3. GitHub | `pr-gate`, branch protection | Blocks the merge of a pull request whose required parts are empty | It cannot stop a pull request from being opened |

## What pr-gate checks

![The boxes of a pull request body are ticked one by one and the Validation section is filled in. pr-gate is failing until everything is filled in, then it passes and the barrier opens.](docs/pr-gate-animated.svg)

`pr-gate` only sees that the boxes are ticked. It cannot know whether someone really read the code, so it does not replace a review.

## Use it for a new repository

1. Press **Use this template** on this page and create your repository.
2. Turn on branch protection. A template does not copy this setting, so run the script once for each repository.
   You need admin rights on the repository and the [GitHub CLI](https://cli.github.com).

   ```sh
   scripts/protect-master.sh OWNER/REPO      # when you work alone
   scripts/protect-master.sh OWNER/REPO 1    # to require one approval from someone else
   ```

![With branch protection on, a direct push to master is blocked, and a pull request with a passing pr-gate goes through.](docs/protect-master-animated.svg)

To turn it off, delete the ruleset under Settings → Rules → Rulesets.

## Add it to an existing repository

Copy `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.github/` and `scripts/`. If a file already exists, merge the
two instead of overwriting yours. `pr-gate` starts working once it is on the default branch.

The `*.ko.md` files are Korean translations. Delete them if you do not need them, along with the Korean template's name in
`tests/test_check_pr.py`. To use the Korean pull request template, replace `.github/pull_request_template.md` with it.

## Change it

- **Required boxes:** edit the `gate:` markers in `.github/pull_request_template.md` together with `REQUIRED` in `.github/scripts/check_pr.py`.
- **Commands that need no prompt:** remove them from `ask` in `.claude/settings.json`.
- **Dependabot:** its pull requests skip the check. Change that in `.github/workflows/pr-gate.yml`.

Run the tests with `python3 -m unittest discover tests`.

The idea comes from the contribution rules of [Strata](https://github.com/Niko1221/Strata).
