# Event-Driven Repository Automation System

A hands-on GitHub Actions project demonstrating event-driven
repository automation.

## Objective

Build a secure, maintainable automation system that responds
to repository events and performs appropriate engineering tasks.

## Current Capabilities

- Push-triggered repository validation
- Branch-based workflow filtering
- Glob patterns and negative branch patterns
- Branch re-inclusion using pattern ordering
- Changed-file filtering
- Automatic repository checkout
- Safe event metadata reporting
- Repository structure and Python syntax validation
- Application execution and automated unit testing
- Least-privilege workflow permissions

## Branch Trigger Policy

Included branches:

- main
- develop
- feature/\*\*
- release/\*\*

Excluded branches matching feature/wip/** are re-included
when they match feature/wip/approved/**.

Tag pushes are not included in the current trigger policy.

## Path Trigger Policy

Validation runs for eligible branch pushes affecting:

- src/
- tests/
- scripts/
- .github/workflows/
- .gitattributes

Documentation-only changes do not trigger validation.

Both branch and path filters must be satisfied.

## Local Validation

Run from the repository root:

    bash scripts/validate-repository.sh

## Experiments

Inactive experimental workflow templates are stored in:

    labs/event-experiments/

Activate templates only on controlled experiment branches.

## Project Progress

- Milestone 01: Baseline push automation
- Milestone 02: Branch-based automation
- Milestone 03: Path-based automation

See docs/event-trigger-matrix.md for execution status.

## Technology

- GitHub Actions
- GitHub-hosted Ubuntu runners
- Bash
- Python

Path-filter documentation experiment.

Path exclusion lab: documentation change.
