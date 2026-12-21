## Milestone 05 - Pull Request Automation

| Event          | Base    | Changed files       | Expected PR workflow | Status  |
| -------------- | ------- | ------------------- | -------------------- | ------- |
| Open PR        | main    | src/                | Run                  | Pending |
| Update PR head | main    | Relevant PR changes | Run                  | Pending |
| Reopen PR      | main    | Relevant PR changes | Run                  | Pending |
| Open PR        | develop | src/                | No run               | Pending |
| Open PR        | main    | Documentation only  | No run               | Pending |
| Close PR       | main    | Relevant changes    | No run               | Pending |

Pull request branch filters evaluate the destination
(base) branch.

Push and pull request workflows may both run when new
commits are pushed to the head branch of an open PR.
