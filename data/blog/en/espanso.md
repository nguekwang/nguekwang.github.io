---
title: espanso
genre: linux
---

## main

# Espanso

# INCANTATIONES
## Namespace
| Matchfile name | Prefix | Explanation |
|:---:|:---:|:---:|
|proofreading.yml|`pr:`|Each option determine the proofreading strictness, sentence style|
|translation.yml|`tr:`|Each option determine the target languages|

## Prerequisite
It uses Espanso

## SETUP
> Archlinux
```sh
make espanso
make <category-name>
```
> Macbook
```sh
make espanso-mac
make <category-name>
```

## `espanso edit` on Windows
`espanso edit` opens the match file in an editor chosen from the `EDITOR` /
`VISUAL` environment variable. On Windows, espanso's own config file has no
effect on this — the editor must be set via a system/user environment
variable, otherwise it falls back to Notepad.

To make it open in VSCode instead:
1. Open **Settings > System > About > Advanced system settings >
   Environment Variables**.
2. Add a new variable (User or System) named `EDITOR` with value `code`.
   - `code` must be on `PATH` (VSCode's installer offers an "Add to PATH"
     option; if it's missing, re-run the installer or add
     `%LOCALAPPDATA%\Programs\Microsoft VS Code\bin` to `PATH`).
3. Restart the terminal (and espanso, if running) so it picks up the new
   environment variable.

Equivalent one-liner in PowerShell (user-level):
```powershell
[Environment]::SetEnvironmentVariable("EDITOR", "code", "User")
```

## Slack mentions ending up as dead plain text

Symptom: expanding a Slack boilerplate snippet types the text correctly,
but `@name` never becomes a real (highlighted, notifying) mention — it just
sits there as plain gray text.

Cause: Slack only creates a real mention when you *accept* a suggestion
from its own autocomplete dropdown (Tab/Enter/click). It never converts
typed or pasted `@name` text on its own — espanso finishing the paste/type
doesn't trigger that acceptance.

Fix: write mentions as `@name\t` (a literal Tab right after the name) in
the snippet's `replace` string. With the `Inject` backend, that Tab is a
real simulated keypress, so it accepts whatever Slack's dropdown has
highlighted — same as pressing Tab by hand — before the rest of the
snippet continues. See `espanso/match/slack.yml` for the pattern and
`espanso/config/slack.yml` for the app-specific override (pins `backend:
Inject` and adds a bit of injection delay so Slack's dropdown has time to
render before the Tab fires — too fast and the Tab arrives before there's
anything to accept, and the mention dies again).

Notes:
- Clipboard-based injection can't do this at all — a pasted `\t` is just a
  tab character, not a keystroke Slack's UI reacts to.
- Use a handle specific enough that Slack's dropdown highlights the right
  person immediately.
- Special mentions (`@channel`, `@here`, `@everyone`) are always valid as
  typed text and don't need the Tab-accept trick.
