# Command line shortcuts

**There is no exercise.** Read this once, then practice in your second tab. These keys work on the line where you type commands, in every folder and every project.

You already know two of them: **Tab** completes a name, and the **Up arrow** brings back the last command. The rest let you fix a long command without the mouse and without retyping it.

![The command dbt run -s fct_orders --defer with the cursor after fct_orders. Ctrl+W deletes the word fct_orders. Ctrl+U clears everything before the cursor. Ctrl+A jumps to the start and Ctrl+E jumps to the end.](../../images/stage1/shortcuts/01_cursor_keys.png)

## Move the cursor

| Keys | Does |
|------|------|
| **Ctrl + A** | Jump to the start of the line |
| **Ctrl + E** | Jump to the end of the line |
| **Ctrl + B** | One letter back |
| **Ctrl + F** | One letter forward |
| **Option + B** (Mac) / **Alt + B** (WSL) | One word back |
| **Option + F** (Mac) / **Alt + F** (WSL) | One word forward |
| **Option + click** (Mac) | Put the cursor where you click |

**Option keys on a Mac.** In Terminal.app, Option + B types a symbol until you turn on Settings, then Profiles, then Keyboard, then **Use Option as Meta key**. In iTerm2, set Settings, then Profiles, then Keys, then **Left Option key** to **Esc+**.

## Delete

| Keys | Does |
|------|------|
| **Ctrl + W** | Delete the word before the cursor |
| **Ctrl + U** | Clear the line. On Mac (zsh) it clears all of it. On WSL (bash) it clears everything before the cursor |

## History and the screen

| Keys | Does |
|------|------|
| **Up arrow** | The previous command. Press again to go further back |
| **Ctrl + R** | Search every command you ran before |
| **Tab** | Complete a command or file name |
| **Ctrl + L** | Clear the screen. Same as typing `clear` |
| **Ctrl + C** | Stop the command that is running, or throw away the line you are typing |

**Ctrl + R** saves the most time. Press it, then type a few letters of an old command, such as `ssh`. The newest match appears. Press **Ctrl + R** again for older matches. **Enter** runs it. **Right arrow** puts it on the line so you can edit it first. **Ctrl + G** cancels.

## Try it

In your second tab, type this, but do **not** press Enter:

```bash
$ echo one two three four
```

1. Press **Ctrl + W**. `four` is gone.
2. Press **Ctrl + A**, then **Ctrl + E**. The cursor jumps to the start, then to the end.
3. Press **Ctrl + U**. The line is empty.
4. Press **Ctrl + R** and type `cd`. Your last `cd` comes back. Press **Ctrl + G** to cancel.

## Common mistakes

- **Ctrl + S froze the terminal.** That pauses output on some setups. Press **Ctrl + Q** to unfreeze it.
- **You pressed Cmd instead of Ctrl on a Mac.** These are **Control** keys. Cmd + W closes the tab.
- **Option + B typed `∫`.** Turn on the Option key setting above.

Press `n` to continue.
