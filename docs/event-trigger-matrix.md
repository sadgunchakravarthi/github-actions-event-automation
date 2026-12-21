## Milestone 04 - Tag-Driven Release Automation

| Event                   | Reference        | Expected workflow     | Expected                 | Status        |
| ----------------------- | ---------------- | --------------------- | ------------------------ | ------------- |
| Relevant branch push    | main             | Repository Automation | Run                      | Pending       |
| Documentation-only push | main             | Repository Automation | No run                   | Pending       |
| New tag push            | v1.0.0           | Release Validation    | Run                      | Pending       |
| New tag push            | v1.1.0           | Release Validation    | Run                      | Pending       |
| New tag push            | v2.0.0           | Release Validation    | Run                      | Not attempted |
| New tag push            | v1.0.0-rc.1      | Release Validation    | No run                   | Pending       |
| Local tag creation      | v1.0.0           | None                  | No run                   | Pending       |
| Existing tag update     | Matching version | Release Validation    | Job skipped if triggered | Not attempted |

Release validation reuses scripts/validate-repository.sh.

Path filters are not evaluated for tag pushes.

No actual packages, GitHub releases or deployments are created.
