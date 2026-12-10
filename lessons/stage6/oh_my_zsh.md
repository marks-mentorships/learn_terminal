# Oh My Zsh: themes and plugins (Mac, optional)

**This lesson is optional.** There is no exercise. Your terminal already works. Oh My Zsh just makes it prettier and a bit friendlier. Skip it if you like your terminal as it is.

## What is it?

**Oh My Zsh** is a free add-on for zsh. It gives you two things:

- **Themes** change what your prompt looks like (the text before your cursor). Some show the current Git branch.
- **Plugins** add shortcuts and features, for example short aliases for Git commands.

![Before: the plain zsh prompt sam@macbook ~ %. After: the Oh My Zsh prompt with an arrow, the folder name shop and the Git branch main.](../../images/stage6/oh_my_zsh/01_prompt_before_after.png)

## Warning: it rewrites `~/.zshrc`

You learned in stage 5 that `~/.zshrc` holds your aliases, exports and PATH changes. The Oh My Zsh installer **replaces** that file with its own template. Oh My Zsh saves your old one as `~/.zshrc.pre-oh-my-zsh`, but do not count on it. **Make your own backup first:**

```bash
cp ~/.zshrc ~/.zshrc.bak
```

After the install, open the backup and copy back the lines you still need (your aliases, `export` lines, PATH lines) to the **bottom** of the new `~/.zshrc`. Then run `source ~/.zshrc`.

![Step 1: cp copies ~/.zshrc to ~/.zshrc.bak. Step 2: the installer replaces ~/.zshrc with its own template. Step 3: you copy your alias and export lines from the backup to the bottom of the new file.](../../images/stage6/oh_my_zsh/02_zshrc_backup.png)

## Install

Use only the command from the official site, [ohmyz.sh](https://ohmyz.sh):

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

> **Security note.** This downloads a script and runs it at once. Only do this with a URL from the tool's official site. Never paste a command like this from a random message or video comment.

The installer may ask if you want to make zsh your default shell. On a Mac it already is, so answer `Y` or press Enter.

## Themes

Open `~/.zshrc` in any editor (`nano ~/.zshrc` works). Find this line near the top:

```bash
ZSH_THEME="robbyrussell"
```

Change the name between the quotes, then run `source ~/.zshrc`. Good starting points: `robbyrussell` (the default), `agnoster` (needs a special font), `random` (a surprise each time you open a terminal). The full list with screenshots is on the Oh My Zsh wiki.

![The new ~/.zshrc file with ZSH_THEME on top for the prompt theme, the plugins line with names separated by spaces, the source line, and a spot at the bottom for your own aliases. Then run source ~/.zshrc.](../../images/stage6/oh_my_zsh/03_zshrc_anatomy.png)

### A theme to try: `jonathan`

`jonathan` draws a line across the whole window. It shows your folder and Git branch on the first line, plus the time, your user name and your computer name. It needs no special font. The top of your `~/.zshrc` looks like this:

```bash
# Path to your Oh My Zsh installation.
export ZSH="$HOME/.oh-my-zsh"

ZSH_THEME="jonathan"

source $ZSH/oh-my-zsh.sh
```

You will run `source ~/.zshrc` a lot while you try themes. Give it a short name with an alias at the bottom of the file:

```bash
alias refresh='source ~/.zshrc'
```

To switch themes later, change the `ZSH_THEME` value, save, and type `refresh`.

![In ~/.zshrc, ZSH_THEME="jonathan" sets the look and plugins=(git) is where plugins go. Change ZSH_THEME, run refresh, which is source ~/.zshrc, and you get the new prompt.](../../images/stage6/oh_my_zsh/06_jonathan_theme.png)

## Plugins

Plugins are listed in `~/.zshrc`:

```bash
plugins=(git)
```

The `git` plugin is on by default. It adds short aliases such as `gst` for `git status`. Two popular extras need a download first:

```bash
git clone https://github.com/zsh-users/zsh-autosuggestions ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-autosuggestions
git clone https://github.com/zsh-users/zsh-syntax-highlighting ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting
```

Then add them to the list (separated by spaces, not commas):

```bash
plugins=(git zsh-autosuggestions zsh-syntax-highlighting)
```

![The folder ~/.oh-my-zsh/custom/plugins holds example, zsh-autosuggestions and zsh-syntax-highlighting. The names in plugins=(...) must match those folders, separated by spaces and not commas.](../../images/stage6/oh_my_zsh/05_plugin_folders.png)

- `zsh-autosuggestions` shows a grey hint of a past command as you type. Press the **Right arrow** to accept it.
- `zsh-syntax-highlighting` colors a command green when it is valid and red when it is not.

![Left: zsh-autosuggestions shows a grey hint, tus, after you type git sta, and the Right arrow accepts it. Right: zsh-syntax-highlighting marks ls as valid and lss as a typo.](../../images/stage6/oh_my_zsh/04_plugins.png)

Run `source ~/.zshrc` to try them.

## How to undo it

```bash
uninstall_oh_my_zsh
```

Or put your backup back: `cp ~/.zshrc.bak ~/.zshrc`.

## Common mistakes

- **Your aliases disappeared.** They are in your backup. Copy them to the bottom of `~/.zshrc`.
- **Strange symbols in the prompt.** The theme needs a special font. Switch back to `robbyrussell`.
- **Plugin "not found" at startup.** You added it to `plugins=(...)` but did not `git clone` it, or you used commas.

Press `n` to continue.
