# Working on indiepoplive

This repository is an **Antigravity app factory** modeled on `gemini-organizer`
and `gemini-instructions`. It is checked into version control with its own rules
(`AGENTS.md`), skill (`.agents/skills/do-issue/SKILL.md`), issue templates, PR
template, and CI workflow so every bug and feature follows the same repeatable
loop.

## Every change goes issue, plan, branch, test, PR, merge

1. **Issue.** Start from a GitHub issue (`bug` or `enhancement`). If the user
   asks for a change that does not have an issue yet, open one first. Problems
   noticed along the way get their own issue; do not fold them into the current
   change.
2. **Plan.** Before editing any code, post a short `## Plan` comment on the
   issue covering:
   - What will change
   - How it will be tested
   - Anything intentionally left out
   If the issue is unclear or has more than one reasonable outcome, pause and
   ask the user before building.
3. **Branch.** Start from an up-to-date `main`:
   - Features: `feature/<issue>-<short-name>`
   - Bugs: `fix/<issue>-<short-name>`
   Never commit directly to `main`.
4. **Build and test.** Keep changes minimal and focused on the issue.
   - Run the test suite: `python3 -m unittest discover -s tests -v`
   - Add tests for new or changed behavior; for a bug, add a test that fails
     without the fix.
   - For HTML, CSS, web, or UI changes, visually inspect the rendered output
     using Antigravity's built-in browser subagent before opening or merging the
     PR.
5. **Pull request.** One issue per PR, using `.github/pull_request_template.md`.
   Include `Closes #<issue>` in the body and state what was tested and what was
   not tested (or left out).
6. **Auto-merge after CI.** When the user asks for an issue to be done, that
   covers merging it once CI passes. Merge **only** after the `test` check
   passes on the latest commit, using a merge commit (`--merge`). Then switch
   back to `main`, pull, and confirm the issue closed.

## Stop and ask before merging if

- Any local test or CI check fails.
- The change grew beyond the scope of the issue.
- The change would alter or delete existing saved archive data, schemas, or
  identifiers destructively.
- Requirements are ambiguous and require a product decision.

## Keep out of the repo

Never commit personal data, `.env` files, API keys, tokens, `.wrangler/` local
state, raw audio exports (`*.wav`, `*.flac`, `*.aiff`, `*.mp3`, `*.m4a`),
private photos, or generated build outputs. That includes GitHub issues, PRs,
comments, and test fixtures—always use made-up example data in tests.

Never bypass TLS certificate verification, branch protections, CAPTCHAs, bot
checks, or permission checks to force a step through.

## GitHub CLI notes

Prefer the installed Antigravity **GitHub** plugin's `gh` CLI wrapper (or the
user's authenticated `/usr/local/bin/gh` if the plugin wrapper has TLS errors).
Do not disable certificate checks.
