# Event trigger matrix and verification record

This document describes the integrated Project 03 implementation. Verified results reference actual GitHub Actions runs reviewed on 23 December 2026. An expected outcome is not marked verified solely because it appears in the YAML.

## Trigger policy

| Event or action | Conditions | Expected result |
|---|---|---|
| Branch push | main, develop, feature/** or release/**; qualifying changed files | Repository Automation runs |
| Branch push | feature/wip/** except feature/wip/approved/** | Repository Automation does not run |
| Branch push | scratch/testing or another unmatched branch | Repository Automation does not run |
| Branch push | Only README.md or docs/ changed | Repository Automation does not run |
| Branch push | At least one qualifying path and a matching branch | Repository Automation runs |
| Tag push | New tag matches v[0-9]+.[0-9]+.[0-9]+ and stable-version regex | Release Validation validates the tagged revision |
| Tag push | Tag matches the glob but fails the stable-version regex | Release Validation fails its version check |
| Tag push | Tag does not match the glob | Release Validation does not run |
| Tag deletion or update | Matching tag, but event.created is not true | Release job is skipped if a run is created |
| PR opened, synchronize, reopened, ready_for_review | Base main and qualifying PR diff | Repository Automation validates the proposed merge |
| PR activity | Base develop or documentation-only diff | Repository Automation does not run for the PR event |
| Convert PR to draft | converted_to_draft is not selected | No PR validation run from that activity |
| Close PR without merging | Base main; merged is false | Pull Request Lifecycle job skipped |
| Merge PR | Base main; merged is true | Pull Request Lifecycle runs; qualifying push to main also triggers Repository Automation |
| Manual dispatch | Manual Repository Validation; full mode | Full validation; syntax-only step skipped |
| Manual dispatch | Manual Repository Validation; syntax-only mode | Syntax checks; full validation step skipped |
| Manual dispatch | show_metadata=false | Manual metadata step skipped |
| Schedule | Default branch; daily at 12:40 PM IST | Scheduled Repository Maintenance runs, subject to GitHub scheduling availability |
| Manual dispatch | Scheduled Repository Maintenance | Same health check; schedule-only metadata step skipped |
| Manual dispatch | Event Behavior Lab; success/failure/skip | Success/intentional failure/success with conditional steps skipped |

**Qualifying paths:** src/**, tests/**, scripts/**, .github/workflows/** and .gitattributes. Push branch filters apply to the pushed branch; pull request branch filters apply to the destination branch. Both branch and path filters must match when both are specified. Tag matching is independent of the branch-path filter in Repository Automation.

## Observed verification evidence

| Test | Observed result | Evidence |
|---|---|---|
| Push on main with final lab present | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51321701805) |
| Push on develop | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/49729515070) |
| Push on nested feature/payment/api | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/49729692602) |
| Push on release/v1 | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/49729757193) |
| Push on feature/wip/approved/login | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/49729990745) |
| Branch exclusion lab, eligible branch | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/49741436211) |
| Release tag v1.0.0 | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/50739376794) |
| Close PR without merge | Correctly skipped | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51031645656) |
| Historical standalone PR validation | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51033283762) |
| Manual full validation | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51261867144) |
| Manual syntax-only validation, metadata disabled | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51262691408) |
| Maintenance manual fallback | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51272570872) |
| Updated push event-inspection script | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51310996371) |
| Consolidated PR validation | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51314829206) |
| Same PR branch update, push run | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51315165832) |
| Same PR branch update, PR run | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51315174861) |
| PR merged; lifecycle job | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51315316222) |
| Post-merge main branch validation | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51315316545) |
| Lab: success | Passed | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51322153834) |
| Lab: intentional failure | Expected failure | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51322189229) |
| Lab: skip | Passed; both experiment steps skipped | [Run](https://github.com/sadgunchakravarthi/github-actions-event-automation/actions/runs/51322211944) |

Negative-filter expectations and individual PR activities not linked to direct evidence above are defined in the trigger policy, not independently verified by absence of a run. PRs #1 and #2 were verified merged into main.

## Pending verification

- Observe a real run with event schedule at the configured daily time; the successful manual fallback does not satisfy this check.
- Start Manual Repository Validation after the event-inspection refactor with show_metadata enabled; verify that Display event metadata reports workflow_dispatch and selected inputs.
- The safe-message exercise is implemented in the lab; a specific command-like test input was not independently verified from logs at the review.

## Troubleshooting checklist

1. No run: check event, activity type, branch or tag filter, paths, workflow enabled status and the relevant workflow revision.
2. Skipped job or step: inspect its if condition and inputs.
3. Failed run: inspect the first failed step and its error/exit status.
4. Tag workflow missing: inspect the tagged commit, not only the current main branch.
5. Disabled merge button: check draft state and merge requirements; an intentionally skipped job is not a failure.
6. Schedule missing: check the default-branch workflow, timezone, enabled status and scheduling delays. Verify actual event=schedule rather than manual fallback.

The standalone pull-request-validation.yml implementation was consolidated into repository-automation.yml; its history remains in Git. The branch-filter experiment template is inactive outside .github/workflows. No additional branches are required for the final documentation update.
