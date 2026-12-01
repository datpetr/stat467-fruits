# GitHub setup

Repository: https://github.com/datpetr/stat467-skillcraft (private).

## Liza and Sam (once)
1. **Account.** Register at https://github.com/signup. Send your username to Petr.
2. **Invitation.** Petr adds you under Settings > Collaborators. GitHub sends an email to your Gmail. Open it, click **View invitation**, then **Accept**. Until you accept, the repository shows "404".
3. **Git.** Install from https://git-scm.com/downloads. Check: `git --version`. Set the name and the email of your GitHub account:
   ```bash
   git config --global user.name "First Last"
   git config --global user.email "you@gmail.com"
   ```
4. **Login.** The simplest way is GitHub CLI.
   - macOS: `brew install gh`
   - Windows: `winget install --id GitHub.cli`
   - Then: `gh auth login`, choose GitHub.com, HTTPS, login with the browser.
   - Without the CLI, VS Code asks you to sign in to GitHub at the first `git clone`.
5. **Clone** (see [`uv_setup.md`](uv_setup.md), step 2).
6. **Check.** Make a small change in your own module file, then commit and push (see [`git_workflow.md`](git_workflow.md)). The commit must appear at https://github.com/datpetr/stat467-skillcraft/commits/master.

## Petr (project head)
- Settings > Collaborators: Liza and Sam have write access.
- Settings > Branches: the default branch is `master`.
- The repository stays private.

## Problems
- "Repository not found": the invitation is not accepted, or `gh auth login` was done with another account.
- "non-fast-forward" on push: run `git pull --rebase origin master`, then push again.
- Never run `git push --force`.
