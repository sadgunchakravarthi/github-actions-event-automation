# Event-Driven Repository Automation System

A hands-on GitHub Actions project demonstrating event-driven CI, simulated release validation, on-demand and scheduled maintenance, and isolated troubleshooting labs. The application is intentionally small so the focus remains on automation.

## Architecture

```text
Push / pull request ──> Repository Automation ──> event inspection ──> validation
Version tag push ────> Release Validation ─────> version check ─────> validation
PR closed ──────────> Pull Request Lifecycle ──> report only if merged
Manual request ─────> Manual Validation ───────> full or syntax-only checks
Clock / manual ─────> Scheduled Maintenance ───> repository health check
Manual request ─────> Event Behavior Lab ──────> isolated learning experiments
```

## Workflow inventory

| Workflow file | Trigger | Purpose |
|---|---|---|
| [repository-automation.yml](.github/workflows/repository-automation.yml) | Branch push; eligible PR activity | Inspect events and validate source code |
| [release-validation.yml](.github/workflows/release-validation.yml) | Newly pushed matching version tag | Validate stable version format and tagged source; simulate release |
| [pull-request-lifecycle.yml](.github/workflows/pull-request-lifecycle.yml) | PR closed targeting main | Report successful merges; skip unmerged closures |
| [manual-validation.yml](.github/workflows/manual-validation.yml) | Manual dispatch | Select full or syntax-only validation and optional metadata |
| [scheduled-maintenance.yml](.github/workflows/scheduled-maintenance.yml) | Daily schedule; manual dispatch | Read-only remote repository health check |
| [lab-event-behavior.yml](.github/workflows/lab-event-behavior.yml) | Manual dispatch | Demonstrate success, failure, skip and safe input handling |

Push validation accepts main, develop, feature/** and release/**, excluding feature/wip/** except feature/wip/approved/**. The path policy includes src/**, tests/**, scripts/**, .github/workflows/** and .gitattributes. PR validation applies the same path policy to PRs targeting main on opened, synchronize, reopened and ready_for_review. A qualifying push to an open PR's source branch can produce separate push and PR validation runs.

Release Validation accepts matching newly created vX.Y.Z tags, then checks the stable version format before validating the tagged revision. It does not publish a package, create a GitHub Release or deploy an application.

Scheduled Maintenance is configured for 12:40 PM IST daily (40 12 * * *, Asia/Kolkata). The manual fallback verifies execution logic, but is not proof of an automatic scheduled trigger.

## Repository layout

```text
.github/workflows/              # Six active workflows, including the isolated lab
src/app.py                      # Python greeting application
tests/test_app.py               # Five unit tests
scripts/validate-repository.sh  # Shared repository validation
scripts/inspect-event.py        # Selected event payload and execution metadata
labs/event-experiments/
  branches-ignore.yml           # Inactive branch-filter experiment template
docs/event-trigger-matrix.md     # Trigger expectations and verification evidence
README.md
.gitattributes
.gitignore
```

## Run locally

From the repository root (Linux/macOS or Git Bash with Python 3):

```bash
bash scripts/validate-repository.sh
```

If Windows Git Bash exposes Python as python rather than python3:

```bash
PYTHON_BIN=python bash scripts/validate-repository.sh
```

The script checks required files, Python version and syntax, runs the application, and executes its unit tests.

## Run on GitHub

Open the repository's **Actions** tab. Select Manual Repository Validation and run it on main with either full or syntax-only validation. Select Scheduled Repository Maintenance to test the maintenance logic immediately. Use the Event Behavior Lab only for deliberate success, failure and skip experiments. The lab is manual-only, so it does not introduce intentional failures into normal CI.

## Security

- Use least-privilege token permissions; repository validation uses contents: read.
- Pin checkout to a full commit SHA and disable credential persistence.
- Read allowlisted event fields rather than dumping the complete context or secrets.
- Pass user input through environment variables rather than interpolating it into shell code.
- Test proposed code using pull_request; do not execute untrusted PR code in a privileged pull_request_target workflow.
- No cloud infrastructure, package publication or deployment is performed.

## Learning milestones

1. Baseline push automation
2. Branch filters
3. Path filters
4. Tag-based release validation
5. Pull request automation
6. Pull request activity types and lifecycle
7. Manual workflow dispatch and typed inputs
8. Scheduling and timezones
9. Contexts, payloads and execution metadata
10. Shared validation workflow consolidation
11. Isolated troubleshooting and event security
12. Integrated project and documentation

## Verification

See [the event trigger matrix](docs/event-trigger-matrix.md) for observed workflow runs, expected exclusions, and pending checks. The implementation is integrated. At the 23 December 2026 review, an automatic schedule execution and a fresh manual run of the updated event-inspection integration had not yet been observed. Earlier manual validation in both modes and the maintenance manual fallback passed.

[GitHub Actions run history](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions)
