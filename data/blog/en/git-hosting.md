---
title: Github
genre: dev-tools
---

# GitHub, GitLab, Gitea, Bitbucket, ...知ってる？Gitホスティングサービスとは

GitHubは、作れる。
bareリポジトリについて

# GitHubを作ろう！

Forgejo, Gitea系
GitLab


# GithubDesktop

`Ctrl + P`

Desktopの変更をGithubにPUSH

`Ctrl + Shift + P`

GithubからFETCH

# gh


## `gh` plugins

Popular gh Plugins and Their Uses

1. gh-copilot

Integrates GitHub Copilot functionality.


Helps generate code snippets or suggestions directly in CLI.


Useful for quick code generation or assistance without leaving terminal.

1. gh-issues

Provides enhanced issue management beyond built-in gh issue commands.


Bulk editing, filtering, or managing multiple issues simultaneously.


Faster triage and workflow for projects with many issues.

1. gh-prs

Advanced pull request workflows.


Supports listing, approving, merging, or checking status with additional filters.


Helps manage PRs more efficiently especially in big repos.

1. gh-release

Manage GitHub Releases easily from CLI.


Create, edit, or delete releases.


Upload binaries/assets to releases.


Useful for automation scripts or release pipelines.

1. gh-org

Manage organization-level tasks.


List members, teams, or manage org settings.


Simplifies org admin tasks without using the web UI.

1. gh-gist

Create and manage GitHub Gists quickly.


Upload snippets or fetch your gists.


Handy for sharing code snippets or notes on the fly.

1. gh-notify

Receive notifications in your terminal.


Manage GitHub notifications with commands to mark as read, filter, or open.


Keeps you up-to-date without switching apps.

1. gh-projects

Manage GitHub Projects boards from CLI.


Create, update, and move cards/issues on project boards.


Great for integrating project management into your CLI workflow.


# `gh` plugins


Popular gh Plugins and Their Uses

1. gh-copilot

Integrates GitHub Copilot functionality.


Helps generate code snippets or suggestions directly in CLI.


Useful for quick code generation or assistance without leaving terminal.

1. gh-issues

Provides enhanced issue management beyond built-in gh issue commands.


Bulk editing, filtering, or managing multiple issues simultaneously.


Faster triage and workflow for projects with many issues.

1. gh-prs

Advanced pull request workflows.


Supports listing, approving, merging, or checking status with additional filters.


Helps manage PRs more efficiently especially in big repos.

1. gh-release

Manage GitHub Releases easily from CLI.


Create, edit, or delete releases.


Upload binaries/assets to releases.


Useful for automation scripts or release pipelines.

1. gh-org

Manage organization-level tasks.


List members, teams, or manage org settings.


Simplifies org admin tasks without using the web UI.

1. gh-gist

Create and manage GitHub Gists quickly.


Upload snippets or fetch your gists.


Handy for sharing code snippets or notes on the fly.

1. gh-notify

Receive notifications in your terminal.


Manage GitHub notifications with commands to mark as read, filter, or open.


Keeps you up-to-date without switching apps.

1. gh-projects

Manage GitHub Projects boards from CLI.


Create, update, and move cards/issues on project boards.


Great for integrating project management into your CLI workflow.


# git lfs


## steps

```shell
git lfs install # Initialize git-lfs in the repository
git lfs track "<pattern>" # Create `.gitattributes` which tells git-lfs which files to track 
git add .gitattributes
git add <large-files>
git commit -m'<commit-message>' # Commit .gitattributes and large files at the same time
git push
```


# steps


```shell
git lfs install # Initialize git-lfs in the repository
git lfs track "<pattern>" # Create `.gitattributes` which tells git-lfs which files to track 
git add .gitattributes
git add <large-files>
git commit -m'<commit-message>' # Commit .gitattributes and large files at the same time
git push
```


Popular gh Plugins and Their Uses

1. gh-copilot

Integrates GitHub Copilot functionality.

Helps generate code snippets or suggestions directly in CLI.

Useful for quick code generation or assistance without leaving terminal.


2. gh-issues

Provides enhanced issue management beyond built-in gh issue commands.

Bulk editing, filtering, or managing multiple issues simultaneously.

Faster triage and workflow for projects with many issues.


3. gh-prs

Advanced pull request workflows.

Supports listing, approving, merging, or checking status with additional filters.

Helps manage PRs more efficiently especially in big repos.


4. gh-release

Manage GitHub Releases easily from CLI.

Create, edit, or delete releases.

Upload binaries/assets to releases.

Useful for automation scripts or release pipelines.


5. gh-org

Manage organization-level tasks.

List members, teams, or manage org settings.

Simplifies org admin tasks without using the web UI.


6. gh-gist

Create and manage GitHub Gists quickly.

Upload snippets or fetch your gists.

Handy for sharing code snippets or notes on the fly.


7. gh-notify

Receive notifications in your terminal.

Manage GitHub notifications with commands to mark as read, filter, or open.

Keeps you up-to-date without switching apps.


8. gh-projects

Manage GitHub Projects boards from CLI.

Create, update, and move cards/issues on project boards.

Great for integrating project management into your CLI workflow.

# `gh` Command Reference

MECE organization: each command appears in exactly one category.

---

## 1 Account & Auth

Manage your identity, credentials, and CLI preferences.

| Command | Purpose |
|---------|---------|
| `gh auth` | Authenticate and manage GitHub accounts |
| `gh config` | Read/write CLI settings (editor, pager, protocol, etc.) |
| `gh ssh-key` | Manage SSH keys on your GitHub account |
| `gh gpg-key` | Manage GPG keys on your GitHub account |
| `gh alias` | Create and manage command shortcuts |

**`gh auth` subcommands**
- `login` / `logout` — add or remove an account
- `status` — show active account and token state
- `refresh` — renew credentials
- `switch` — switch between multiple accounts
- `token` — print the active token
- `setup-git` — configure git to use `gh` for auth

**`gh config` subcommands**
- `get` / `set` — read or write a key
- `list` — show all settings
- `clear-cache` — purge the CLI cache

**`gh alias` subcommands**
- `set` / `delete` — create or remove an alias
- `list` — show all aliases
- `import` — bulk-import aliases from a YAML file

---

## 2 Repository

Create, clone, and manage repositories and code snippets.

| Command | Purpose |
|---------|---------|
| `gh repo` | Full repository lifecycle management |
| `gh gist` | Manage GitHub Gists (single-file snippets) |

**`gh repo` subcommands**
- `create` / `delete` — new repo or remove it
- `clone` / `fork` — local copies
- `list` — enumerate repos for a user/org
- `view` — open or inspect a repo
- `edit` — change settings (visibility, topics, etc.)
- `rename` / `archive` / `unarchive`
- `sync` — pull upstream changes into a fork
- `set-default` — pin a default repo for the current directory
- `deploy-key` — manage deploy keys
- `gitignore` / `license` — browse templates
- `autolink` / `ruleset` — advanced repo settings

**`gh gist` subcommands**
- `create` / `delete` — new gist or remove it
- `clone` — local copy
- `edit` / `rename` — modify content or filename
- `list` / `view` — browse your gists

---

## 3 Collaboration

Manage pull requests, issues, and labels — the day-to-day review workflow.

| Command | Purpose |
|---------|---------|
| `gh pr` | Pull request lifecycle |
| `gh issue` | Issue lifecycle |
| `gh label` | Label management |

**`gh pr` subcommands**
- `create` / `close` / `reopen` / `merge` / `revert`
- `list` / `view` / `status`
- `checkout` — check out a PR branch locally
- `diff` — show changed files
- `edit` — update title, body, assignees, labels, etc.
- `review` — approve / request changes / comment
- `comment` — add a comment
- `ready` — mark draft PR as ready
- `checks` — show CI status
- `update-branch` — rebase/merge base branch in
- `lock` / `unlock` — lock conversation

**`gh issue` subcommands**
- `create` / `close` / `reopen` / `delete`
- `list` / `view` / `status`
- `edit` — update fields
- `comment` — add a comment
- `develop` — manage linked branches
- `transfer` — move to another repo
- `pin` / `unpin`
- `lock` / `unlock`

**`gh label` subcommands**
- `create` / `delete` / `edit`
- `list` — list labels in a repo
- `clone` — copy labels from one repo to another

---

## 4 Projects & Organizations

Manage GitHub Projects boards and organization membership.

| Command | Purpose |
|---------|---------|
| `gh project` | GitHub Projects (v2) boards and items |
| `gh org` | Organization listing |

**`gh project` subcommands**
- `create` / `delete` / `close` / `copy`
- `edit` — rename or change description
- `list` / `view`
- `mark-template` — mark as a template project
- `link` / `unlink` — attach to a repo or team
- `field-create` / `field-delete` / `field-list`
- `item-create` / `item-add` / `item-edit` / `item-archive` / `item-delete` / `item-list`

**`gh org` subcommands**
- `list` — list orgs for the authenticated user

---

## 5 CI/CD (GitHub Actions)

Manage workflows, runs, caches, and the secrets/variables they consume.

| Command | Purpose |
|---------|---------|
| `gh workflow` | Manage workflow definitions |
| `gh run` | Inspect and control workflow runs |
| `gh cache` | Manage Actions caches |
| `gh secret` | Manage encrypted secrets |
| `gh variable` | Manage plaintext variables |

**`gh workflow` subcommands**
- `list` / `view`
- `run` — trigger a `workflow_dispatch` event
- `enable` / `disable`

**`gh run` subcommands**
- `list` / `view` / `watch`
- `cancel` / `rerun` / `delete`
- `download` — fetch artifacts

**`gh cache` subcommands**
- `list` / `delete`

**`gh secret` subcommands**
- `set` / `delete` / `list`

**`gh variable` subcommands**
- `set` / `get` / `delete` / `list`

---

## 6 Releases

Publish and distribute versioned artifacts.

| Command | Purpose |
|---------|---------|
| `gh release` | Manage GitHub Releases and attached assets |

**`gh release` subcommands**
- `create` / `delete` / `edit`
- `list` / `view`
- `upload` / `download` — manage assets
- `delete-asset` — remove a single asset
- `verify` / `verify-asset` — check Sigstore attestations

---

## 7 Developer Environments

Cloud-based development environments.

| Command | Purpose |
|---------|---------|
| `gh codespace` (`gh cs`) | Create and connect to GitHub Codespaces |

**`gh codespace` subcommands**
- `create` / `delete` / `stop` / `rebuild`
- `list` / `view` / `edit`
- `ssh` — open an SSH session
- `code` — open in VS Code
- `jupyter` — open in JupyterLab
- `cp` — copy files to/from a codespace
- `ports` — list forwarded ports
- `logs` — stream codespace logs

---

## 8 Discovery & Navigation

Find content and get an at-a-glance overview.

| Command | Purpose |
|---------|---------|
| `gh search` | Full-text search across GitHub |
| `gh browse` | Open GitHub URLs in the browser |
| `gh status` | Cross-repo overview of your open PRs, issues, and notifications |

**`gh search` subcommands**
- `repos` / `code` / `commits` / `issues` / `prs`

---

## 9 Extensibility & API

Raw API access, extensions, and tooling integration.

| Command | Purpose |
|---------|---------|
| `gh api` | Make authenticated REST or GraphQL API calls |
| `gh extension` | Install and manage third-party `gh` plugins |
| `gh attestation` | Create and verify Sigstore artifact attestations |
| `gh completion` | Generate shell completion scripts |
| `gh copilot` | GitHub Copilot CLI integration (preview) |

**`gh api` key flags**
- `-X METHOD` — override HTTP method
- `-F key=value` — typed field (JSON coercion)
- `-f key=value` — raw string field
- `--paginate` — auto-fetch all pages
- `--jq` — filter output with jq
- `--template` — format with Go template
- `graphql` endpoint — use API v4

**`gh extension` subcommands**
- `install` / `remove` / `upgrade`
- `list` / `search` / `browse`
- `create` — scaffold a new extension
- `exec` — run an extension by name

```sh
git lfs install # Initialize git-lfs in the repository
git lfs track "<pattern>" # Create `.gitattributes` which tells git-lfs which files to track 
git add .gitattributes
git add <large-files>
git commit -m'<commit-message>' # Commit .gitattributes and large files at the same time
git push
```
