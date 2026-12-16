# Event-Driven Repository Automation System

A hands-on GitHub Actions project demonstrating event-driven
repository automation.

## Objective

Build a secure, maintainable automation system that responds
to repository events and performs appropriate engineering tasks.

## Current Capabilities

- Push-triggered repository validation
- Branch-based workflow filtering
- Glob pattern matching
- Negative branch patterns
- Branch re-inclusion using pattern ordering
- Automatic repository checkout
- Safe event metadata reporting
- Repository structure validation
- Python syntax validation
- Application execution
- Automated unit testing
- Least-privilege workflow permissions

## Branch Trigger Policy

The repository automation workflow validates pushes to:

- main
- develop
- feature/\*\*
- release/\*\*

Branches matching feature/wip/** are excluded, except
branches matching feature/wip/approved/**.

Tag pushes are not included in the current trigger policy.

## Local Validation

Run from the repository root:

    bash scripts/validate-repository.sh

## Experiments

Experimental workflow templates are stored in:

    labs/event-experiments/

These templates are inactive until placed in
.github/workflows/ on an appropriate experiment branch.

## Project Progress

Milestone 01: Architecture and baseline push automation.

Milestone 02: Branch-based automation.

See docs/event-trigger-matrix.md for verification status.

## Technology

- GitHub Actions
- GitHub-hosted Ubuntu runners
- Bash
- Python
