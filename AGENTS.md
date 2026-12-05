# Instructions for repository agents

Read [CLAUDE.md](CLAUDE.md) and [session-craft](.claude/skills/session-craft/SKILL.md) at the start
of work. Follow the branch, validation and export rules documented there.

## Implementation handoff integrity

Before recommending a merge for any milestone, inspect modified, staged, untracked and relevant
ignored production files. Confirm the intended commit includes every approved implementation
change and tracks every required production asset. Check for milestone-critical work that exists
only locally. Preserve unpublished work and reuse approved art. Commit and push the complete
approved implementation, then open or update the PR using the existing branch workflow.

Verify that local HEAD, the remote branch HEAD and the PR head SHA match. Inspect the actual PR
diff for the approved code and assets. Verify that both required CI runs (push and pull request)
passed on that exact head. Report **NOT READY TO MERGE** when CI is pending, any approved work
remains unpublished or any check is unverified or failed. For artwork, distinguish standalone
previews, local integration and published production integration. Local-only work is never
merge-ready.

Every final implementation handoff includes the PR URL, exact local HEAD and remote PR head SHA,
working-tree status, confirmation that all approved production assets are tracked, CI status on
that head, any outstanding local or unpublished changes, and an explicit merge recommendation.
After the owner merges, verify the approved changes in the resulting `main` tree, including after
a squash merge. Confirm main CI and deployment where applicable before beginning the next
milestone. See [the Meru incident](docs/decisions.md#implementation-handoff-integrity).
