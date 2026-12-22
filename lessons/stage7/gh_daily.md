# Daily `gh` commands

## The idea

You are logged in. Now use `gh` for the small jobs you do on GitHub every day: get a repo, share a repo, open a pull request, check what is waiting. Each job is one short command.

Here is the loop most days look like:

1. `gh repo clone` to get the project.
2. `git switch -c my-change`, edit files, `git commit`, `git push`.
3. `gh pr create` to ask for your change to be merged.
4. `gh pr list` and `gh issue list` to see what is waiting.

![The daily loop as five boxes joined by arrows: gh repo clone, git switch -c and edit, git push, gh pr create, then gh pr list.](../../images/stage7/gh_daily/01_daily_loop.png)

In every example below, `your-name` is your GitHub account and `my-notes` is a repo. Use your own names.

## 1. Get a repo: `gh repo clone`

```bash
gh repo clone your-name/my-notes
```

It prints:

```
Cloning into 'my-notes'...
```

Then it downloads the files into a new folder called `my-notes`. Go in with `cd my-notes`.

`OWNER/REPO` means the account name, a slash, and the repo name. You can copy it from the repo page on GitHub.

How is it different from `git clone`? You do not need the long URL. And `gh` uses the protocol you picked in `gh auth login`. If you chose SSH, it clones over SSH. See what it uses with:

```bash
gh config get git_protocol
```

![Two ways to clone: git clone needs the full address git@github.com:your-name/my-notes.git, while gh repo clone only needs your-name/my-notes and fills in the rest using SSH.](../../images/stage7/gh_daily/02_clone_compare.png)

## 2. Share a folder: `gh repo create`

You have a local folder with a Git history, and you want it on GitHub. Go into the folder and run:

```bash
cd ~/my-notes
gh repo create my-notes --private --source=. --push
```

- `my-notes` is the name of the new repo.
- `--private` means only you can see it. Use `--public` for everyone.
- `--source=.` means "use the folder I am in". The dot is the current folder.
- `--push` sends your commits up right away.

It prints:

```
✓ Created repository your-name/my-notes on github.com
  https://github.com/your-name/my-notes
✓ Added remote git@github.com:your-name/my-notes.git
✓ Pushed commits to git@github.com:your-name/my-notes.git
```

The folder must already be a Git repo with at least one commit. If not, run `git init`, `git add .` and `git commit -m "first commit"` first.

![A local folder my-notes with two commits, an arrow labelled gh repo create --private --source=. --push, and the same two commits now on GitHub as your-name/my-notes.](../../images/stage7/gh_daily/03_repo_create.png)

Not sure about the flags? Run it with nothing after it:

```bash
gh repo create
```

`gh` then asks questions: create a new repo, push an existing folder, or start from a template. Use the arrow keys and Enter.

## 3. Open a pull request: `gh pr create`

A **pull request** (PR) says: "I made changes on a branch. Please look and merge them." First push your branch:

```bash
git switch -c add-list
git add .
git commit -m "Add shopping list"
git push -u origin add-list
```

Then, from the same branch:

```bash
gh pr create --title "Add shopping list" --body "A new list.md with my first items."
```

It opens a PR **from the branch you are on**. It prints the address of your new PR:

```
Creating pull request for add-list into main in your-name/my-notes

https://github.com/your-name/my-notes/pull/12
```

Useful ways to write it:

- `gh pr create` with no flags asks you for the title and body.
- `gh pr create --fill` takes the title and body from your commit messages. Fast, and good enough for small changes.
- `gh pr create --draft` opens it as a draft, so people know it is not ready.
- `gh pr create --web` opens the browser to write the PR there.

![The branch add-list branching off main with two commits; gh pr create turns that branch into pull request number 12 asking to merge into main.](../../images/stage7/gh_daily/04_branch_to_pr.png)

## 4. Look at pull requests: `gh pr list`

```bash
gh pr list
```

It prints open PRs in the repo you are in:

```
Showing 2 of 2 open pull requests in your-name/my-notes

ID   TITLE                BRANCH         CREATED AT
#12  Add shopping list    add-list       about 1 hour ago
#9   Fix typo in readme   fix-typo       about 3 days ago
```

The number (`#12`) is the one you use with the other commands:

```bash
gh pr view 12
gh pr checkout 12
```

- `gh pr view 12` prints the title, the author, and the description in your terminal. Add `--web` to open it in the browser instead.
- `gh pr checkout 12` switches your local folder to that PR's branch, so you can run the code and test it.
- `gh pr view` with no number shows the PR for the branch you are on.

Want older ones? `gh pr list --state all` shows open, closed and merged. Use `--limit 5` to show fewer.

![gh pr list output as two rows of real data, with the PR number #12 circled and arrows showing gh pr view 12 and gh pr checkout 12 using that number.](../../images/stage7/gh_daily/05_pr_list.png)

## 5. Look at issues: `gh issue list`

An **issue** is a note on GitHub: a bug, a question, or a to-do. It works like pull requests.

```bash
gh issue list
```

```
Showing 2 of 2 open issues in your-name/my-notes

ID  TITLE                 LABELS       UPDATED
#7  Add a tags section    enhancement  about 2 days ago
#5  List is not sorted    bug          about 1 week ago
```

Read one:

```bash
gh issue view 7
```

Open a new one:

```bash
gh issue create --title "Add a recipes page" --body "Put recipes in their own file."
```

It prints the address of the new issue, like `https://github.com/your-name/my-notes/issues/8`. Without `--title` and `--body`, `gh` asks you for them.

Add `--label bug` to `gh issue list` to see only bugs.

## 6. Jump to the browser: `gh browse`

Sometimes you just want the web page.

```bash
gh browse
```

It opens the **home page of the repo you are in**, in your browser. In the terminal it only prints `Opening github.com/your-name/my-notes in your browser.`

A few more:

```bash
gh browse --settings    # the repo's settings page
gh browse 7             # issue or PR number 7
gh pr view 12 --web     # PR 12, in the browser
```

On WSL, the browser may not open by itself. Add `-n` (short for `--no-browser`). It prints the address instead, and you can open it in Windows:

```bash
gh browse -n
```

```
https://github.com/your-name/my-notes
```

![A terminal window with gh browse typed in it, an arrow to a browser window showing github.com/your-name/my-notes, and a note that gh browse -n prints the address instead.](../../images/stage7/gh_daily/06_browse.png)

## Cheat sheet

| I want to... | Command |
|---|---|
| Download a repo | `gh repo clone OWNER/REPO` |
| Put this folder on GitHub | `gh repo create my-notes --private --source=. --push` |
| Open a PR from my branch | `gh pr create --fill` |
| See open PRs | `gh pr list` |
| Read PR 12 | `gh pr view 12` |
| Test PR 12 locally | `gh pr checkout 12` |
| See open issues | `gh issue list` |
| Read issue 7 | `gh issue view 7` |
| Make an issue | `gh issue create` |
| Open the repo in the browser | `gh browse` |
| Open the repo settings | `gh browse --settings` |

## Common mistakes

- **`failed to run git: fatal: not a git repository`**: you are not inside a repo folder. `cd` into one first. `gh pr list`, `gh issue list` and `gh browse` need a repo, unless you add `--repo OWNER/REPO` (or `-R OWNER/REPO`) to say which one.
- **Running `gh pr create` on `main`.** A PR needs a branch with changes. Make one with `git switch -c my-change`, commit, then run it. On `main` you get an error like `head branch "main" is the same as base branch "main", cannot create a pull request`.
- **Running `gh pr create` before `git push`.** `gh` notices the branch is not on GitHub and asks where to push it. Choose your repo. Or run `git push -u origin BRANCH` yourself first.
- **`no pull requests match your search in your-name/my-notes`**: there is nothing to show. The repo has no open PRs, or your filters (`--state`, `--label`) are too narrow. Try `gh pr list --state all`. For issues you see `no issues match your search`.
- **`gh repo create` says the folder is not a Git repo.** Run `git init` and make a first commit.
- **A name that already exists.** Repo names must be unique in your account. Pick another one.

## Next course

You finished Learn Terminal. Take [learn_git_github](https://github.com/marks-mentorships/learn_git_github) next.

This lesson has no exercise. Press `n` to continue.
