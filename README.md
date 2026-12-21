# Event-Driven Repository Automation System

A hands-on GitHub Actions project demonstrating event-driven
repository automation.

## Objective

Build a secure and maintainable automation system that responds
to repository events.

## Current Capabilities

- Push-triggered repository validation
- Branch and path filtering
- Glob and negative patterns
- Tag-triggered release validation
- Stable version-format validation
- Automatic repository checkout
- Safe event metadata reporting
- Repository structure validation
- Python syntax validation
- Application execution and unit testing
- Least-privilege workflow permissions

## Branch Trigger Policy

Repository validation runs on eligible pushes to:

- main
- develop
- feature/\*\*
- release/\*\*

Branches matching feature/wip/** are excluded except
feature/wip/approved/**.

## Path Trigger Policy

Eligible branch pushes must affect:

- src/
- tests/
- scripts/
- .github/workflows/
- .gitattributes

Documentation-only changes do not trigger validation.

## Release Trigger Policy

The Release Validation workflow responds to newly pushed
stable version tags, such as:

- v1.0.0
- v1.1.0
- v2.0.0

The workflow verifies the version format and validates
the source code associated with the tagged commit.

Releases are simulated. No packages are published and
no applications are deployed.

## Local Validation

Run from the repository root:

    bash scripts/validate-repository.sh

## Experiments

Inactive experimental workflow templates are stored in:

    labs/event-experiments/

## Project Progress

- Milestone 01: Baseline push automation
- Milestone 02: Branch-based automation
- Milestone 03: Path-based automation
- Milestone 04: Tag-driven release automation

See docs/event-trigger-matrix.md for execution status.

## Technology

- GitHub Actions
- GitHub-hosted Ubuntu runners
- Bash
- Python

## Pull Request Validation

Pull requests targeting main automatically trigger validation
when relevant application or automation files are changed.

The workflow validates the proposed merged result using the
shared repository validation script.
