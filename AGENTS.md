# Working on <project_name>

Read README.md for the project goal and setup.

## Making a change

- Use the issue's expected outcome to guide the change. Preserve unrelated edits.
- Work on a focused branch. Follow existing conventions and add regression coverage for fixes.
- Run `sh .github/check.sh` from the root. Report what passed, failed or could not run. Repository checks alone do not verify application behavior.
- Review the diff. In the PR, explain how to verify the change and use `Closes #N` only for an issue the change resolves.
- Keep credentials out of source, logs and examples. Document variable names in `.env.example`.

## GitHub Actions

- Pin third-party actions and reusable workflows to full commit SHAs. Add the release version in a comment and verify each SHA against the upstream repository.
- Call shared workflows from `MichaelFarook/infra` using `@main`.
- Call workflows in this repository by relative path.
- Grant the minimum permissions for each job and pass secrets only where required.
- Manage GitHub Actions version updates with Dependabot in `infra` only. Review any third-party action pins outside `infra` manually.
