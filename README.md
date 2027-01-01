# indiepoplive

An **Antigravity app factory** repository for **IndiePopLive**
(`indiepoplive.com`) — an archive of post-punk and indie-pop live concerts from
labels such as **Up Records** and **K Records**, recorded between 1995 and 2000.

Bugs and features are tracked as GitHub issues, and Antigravity plans, branches,
implements, tests, opens a PR, waits for CI, and merges when checks pass.

## What's inside

- `wrangler.jsonc`: Cloudflare Workers static-assets configuration serving
  `./public` with a custom `404.html`.
- `public/`: Static placeholder site (`index.html`, `404.html`, `styles.css`).
- `AGENTS.md`: Always-on Antigravity rules for the issue-to-merge workflow,
  stop-and-ask guardrails, and hygiene rules.
- `.agents/skills/do-issue/SKILL.md`: On-demand Antigravity skill triggered when
  you ask to handle an issue (e.g. `"do issue 4"`).
- `tests/test_repo_setup.py`: Repository governance, template, CI, and hygiene
  tests.
- `tests/test_site.py`: Wrangler config, HTML structure, archive copy, and
  hygiene tests.
- `.github/ISSUE_TEMPLATE/bug.yml` & `feature.yml`: Structured bug and feature
  forms (`bug` and `enhancement` labels).
- `.github/pull_request_template.md`: Standard PR description (`Closes #`).
- `.github/workflows/test.yml`: GitHub Actions CI running the unit test suite on
  PRs and pushes to `main`.

## Preview locally

```bash
python3 -m http.server --directory public 8787
```

Or with Wrangler:

```bash
npx wrangler dev
```

## App-factory change workflow

1. Open a **Bug** or **Feature** issue on GitHub (or ask Antigravity to open
   one).
2. Tell Antigravity `"do issue <N>"`.
3. Antigravity posts a `## Plan` comment on the issue, then creates a branch
   (`feature/<N>-...` or `fix/<N>-...`).
4. Antigravity implements the change, runs tests (plus visual checks for UI/HTML
   changes), and opens a PR with `Closes #<N>`.
5. When GitHub Actions `test` passes, Antigravity merges the PR with a merge
   commit, returns to `main`, pulls, and confirms the issue closed.

## Run tests locally

```bash
python3 -m unittest discover -s tests -v
```

## Deployment

Connected to **Cloudflare Workers** (assets-only, deploying from `main` via
`npx wrangler deploy`) and served on `indiepoplive.com`.

## Notes

- Raw audio recordings, `.env` files, tokens, `.wrangler/` state, and build
  outputs are kept out of git (see `.gitignore` and `AGENTS.md`).
