---
name: do-issue
description: >-
  Execute the full app-factory workflow for a GitHub issue in this repository:
  read the issue, post a plan comment, create a feature/fix branch, implement
  and test the change, open a PR with Closes #<issue>, wait for CI to pass,
  auto-merge with a merge commit, and return to main. Use when the user says
  "do issue <N>", "work on issue <N>", or asks to build/fix a numbered GitHub
  issue.
---

# Do Issue Workflow

Follow `AGENTS.md` strictly when handling a GitHub issue end to end.

## Steps

1. **Read the issue.**
   Fetch issue `#<N>` including its title, body, labels, and existing comments.
   Confirm the repo is on clean `main` and up to date (`git status`,
   `git checkout main && git pull`).

2. **Post a plan comment on the issue.**
   Before making edits, post a short comment titled `## Plan` containing:
   - What will change (files / behavior)
   - How it will be tested (unit tests + visual check if UI/HTML changes)
   - Anything left out / out of scope
   If the issue is ambiguous or requires a decision between meaningfully
   different approaches, stop and ask the user before branching or coding.

3. **Create a branch.**
   From up-to-date `main`:
   - `feature/<N>-<short-slug>` for `enhancement` issues
   - `fix/<N>-<short-slug>` for `bug` issues
   Never commit directly to `main`.

4. **Implement and test.**
   - Keep changes minimal and scoped strictly to issue `#<N>`.
   - Log unrelated bugs or ideas as separate issues instead of folding them in.
   - Add tests for changed behavior (for bugs, write a regression test that fails
     without the fix).
   - Run `python3 -m unittest discover -s tests -v`.
   - If the change affects rendered HTML, CSS, or UI, visually inspect it using
     Antigravity's built-in browser subagent.

5. **Open a pull request.**
   - Commit with a clear message referencing `#<N>` and push the branch.
   - Open a PR against `main` following `.github/pull_request_template.md`,
     including `Closes #<N>`, `What changed`, `Testing`, and
     `Not tested, or left out`.

6. **Wait for CI and auto-merge.**
   - Verify the `test` GitHub Actions check passes on the latest PR commit.
   - If tests/CI fail, the change grew past the issue, or it would destructively
     alter saved data/schemas, **stop and ask** before merging.
   - Once CI is green, merge using a merge commit (`--merge`).
   - Switch back to `main`, pull, and confirm issue `#<N>` is closed.
   - Report the issue URL, PR URL, summary of changes, and verification status
     back to the user.
