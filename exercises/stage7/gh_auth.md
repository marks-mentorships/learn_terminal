# Exercise: Install `gh` and log in

## Goal

Install the GitHub CLI and log in to github.com with it.

## Before you start

Open a **second terminal tab**. Check if you already have it: `gh --version`.

## Steps

**1. Install `gh`.**

Mac:

```bash
brew install gh
```

WSL:

```bash
sudo apt update
sudo apt install -y gh
gh --version
```

If `gh` is missing or the version is very old, follow the **official apt repository** steps in the lesson (the long command from cli.github.com), then run `gh --version` again.

**2. Log in.**

```bash
gh auth login
```

Pick `GitHub.com`, then `SSH`, then `Login with a web browser`. Copy the one-time code, press Enter, paste the code in the browser and authorize.

**3. Check.**

```bash
gh auth status
```

It should say `Logged in to github.com`.

**4.** Go back to the course window and press `v`.

## What the verifier checks

- `gh auth status` prints `Logged in to github.com`.

## If it fails

| What you see | Fix |
|--------------|-----|
| `gh: command not found` | Open a new tab. WSL: use the official apt repo steps. |
| `You are not logged into any GitHub hosts` | Run `gh auth login` and finish the browser step. |
| WSL: the browser does not open | Open the printed URL in Windows yourself and type the code. |
| The code expired | Run `gh auth login` again. |

## After you pass

One lesson is left: the daily `gh` commands. Press `n`.
