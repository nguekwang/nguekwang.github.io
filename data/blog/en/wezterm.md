---
title: WezTerm
genre: linux
---

WezTerm is a GPU-accelerated, cross-platform terminal emulator and multiplexer written in Rust, configured entirely in Lua. Unlike static-config terminals (Alacritty, foot), WezTerm exposes a full Lua API with event hooks, runtime object manipulation, and a plugin system — making it closer to a programmable terminal platform than a simple emulator. Unlike static config formats (YAML/TOML), Lua enables fully programmatic, dynamic configuration portable across machines.

## 1 meta / config

### Installation

- Available on Linux, macOS, Windows 10, FreeBSD, NetBSD
- Arch Linux: `extra/wezterm` (stable, may lag upstream) or `aur/wezterm-git` (HEAD — recommended for latest Kitty/Neovim protocol support)
- Config file: `~/.config/wezterm/wezterm.lua`
- Hot-reload on file change — no restart required (`automatically_reload_config = true`)
- Wayland: enabled by default when `WAYLAND_DISPLAY` is set; disable with `enable_wayland = false`. X11 fully supported as a fallback.

### Config System

- Written entirely in **Lua** — Turing-complete, supports conditionals, functions, loops, and modules
- `wezterm.config_builder()` — typed config construction with validation
- `wezterm.GLOBAL` — persistent key-value store across config reloads
- `wezterm.reload_configuration()` — trigger reload programmatically
- `wezterm.add_to_config_reload_watch_list()` — watch additional files for changes
- Platform detection via `wezterm.target_triple`, `wezterm.hostname()`

### Rendering Backend

- GPU-accelerated via **WebGPU** (default) with OpenGL/EGL fallback
- `front_end` — choose rendering backend (`WebGpu`, `OpenGL`, `Software`)
- `webgpu_preferred_adapter` — select specific GPU
- `webgpu_power_preference` — `HighPerformance` or `LowPower`
- `max_fps` — cap frame rate

### Font Configuration

- `wezterm.font()` / `wezterm.font_with_fallback()` — specify font family and fallback chain
- `font_size`, `line_height`, `cell_width` — metric overrides
- `font_rules` — per-attribute font overrides (bold, italic, bold-italic)
- `harfbuzz_features` — enable/disable OpenType features (e.g., ligatures: `calt=0`)
- `font_hinting`, `font_antialias`, `font_rasterizer` — rendering quality
- `wezterm ls-fonts` — CLI: inspect resolved fonts and fallback chain

### Color & Appearance

- `color_scheme` — select from 700+ built-in schemes
- `wezterm.color.get_builtin_schemes()` — enumerate all schemes programmatically
- `wezterm.color.load_base16_scheme()` / `load_terminal_sexy_scheme()` — load external formats (`[terminal.sexy](http://terminal.sexy/)`)
- `colors` table — override individual palette entries
- `window_background_gradient` — linear or radial gradient backgrounds
- `background` — layered background with image, color, and opacity
- Platform blur: `macos_window_background_blur`, `kde_window_background_blur`, `win32_system_backdrop`
- Dynamic theming — switch scheme based on OS dark/light mode at runtime (`wezterm.gui.get_appearance()`)
- Per-window config overrides — different theme per window

## 2 Terminal Emulation (Core)

### Rendering

- True color (24-bit) support
- Ligatures via HarfBuzz font shaping
- Color Emoji + Nerd Font glyph rendering
- Underline, double-underline, italic, bold, strikethrough
- Kitty graphics protocol — inline image rendering (used by `image.nvim`)
- iTerm2 image protocol + built-in `imgcat` command (`wezterm imgcat <file>`)
- Sixel graphics (experimental)

### Input

- Kitty keyboard protocol — disambiguates historically ambiguous key chords (e.g. `Ctrl-I` vs `Tab`); required by Neovim 0.10+ (`enable_kitty_keyboard = true`)
- IME support for CJK input (`use_ime = true`)
- SGR-style mouse reporting (compatible with vim, tmux)
- Fully rebindable keys and mouse bindings; leader key support (tmux-style `Ctrl-B` equivalent, `config.leader`)
- Key Tables — modal keybinding layers; activate with `ActivateKeyTable`, pop with `PopKeyTable` (Vim-style modes)
- Command Palette — `ActivateCommandPalette`; fuzzy-search all available actions

### Text Selection & Clipboard

- xterm-style mouse selection, bracketed paste support, `Shift-Insert` paste
- Primary selection + clipboard independently configurable

## 3 manipulation (CRUD)

### Create

- **Windows**: `wezterm.mux.spawn_window{}` (spawn with optional command/cwd); `SpawnWindow` key action; `SpawnCommandInNewWindow`
- **Tabs**: `SpawnTab` (new tab in current domain); `SpawnCommandInNewTab`; `window:spawn_tab{}` (Lua, on a specific mux window)
- **Panes**: `SplitHorizontal` / `SplitVertical`; `SplitPane` (full options: size, direction, command, domain); `pane:split{}` (Lua)
- **Workspaces**: `SwitchToWorkspace { name = "name", spawn = {...} }`; `wezterm.mux.spawn_window{ workspace = "name" }`
- **Remote connections**: `wezterm ssh <host>` (built-in SSH client, native tabs); `ssh_domains` config; `tls_servers`/`tls_clients` (encrypted remote mux over TCP); `unix_domains` (local mux over Unix socket); `wsl_domains` (WSL integration); `wezterm serial` (serial ports, embedded/Arduino)

### Read

- **Pane state**: `pane:get_foreground_process_name()`, `pane:get_foreground_process_info()`, `pane:get_current_working_dir()`, `pane:get_dimensions()`, `pane:get_cursor_position()`, `pane:get_lines_as_text(n)`, `pane:get_logical_lines_as_text(n)`, `pane:get_lines_as_escapes(n)`, `pane:get_semantic_zones()`, `pane:get_user_vars()`, `pane:has_unseen_output()`, `pane:is_alt_screen_active()`
- **Tab & window state**: `tab:panes_with_info()`, `window:active_pane()`, `window:active_tab()`, `window:active_workspace()`, `window:get_dimensions()`, `window:get_appearance()` (Dark/Light), `wezterm.mux.get_workspace_names()`, `wezterm.mux.all_windows()`
- **Process info**: `wezterm.procinfo.get_info_for_pid(pid)`, `wezterm.procinfo.current_working_dir_for_pid(pid)`, `wezterm.procinfo.executable_path_for_pid(pid)`
- **Scrollback & selection**: Searchable Scrollback (`Ctrl-Shift-F`, regex/substring); Copy Mode (Vim-like navigation); Quick Select Mode (`Ctrl-Shift-Space`, pattern-match tokens to clipboard); `window:get_selection_text_for_pane(pane)`

### Update

- **Layout**: `AdjustPaneSize`; `TogglePaneZoomState`; `RotatePanes`; `tab:rotate_clockwise()` / `tab:rotate_counter_clockwise()`; `SplitPane` with `size` (exact proportions)
- **Naming & metadata**: `SetTabTitle` / `tab:set_title()`; `SetWindowTitle` / `window:set_title()`; `SwitchToWorkspace { name }` (rename by switching); `wezterm.mux.rename_workspace()`; `pane:inject_output()`
- **Per-window config override**: `window:set_config_overrides{}`, `window:get_config_overrides()`, `window:effective_config()` — use for dynamic theming, per-host font size, per-workspace color scheme
- **Status bar**: `window:set_left_status()` / `window:set_right_status()`; `wezterm.format{}` (styled text spans); `wezterm.nerdfonts` (glyph names); updated via `update-status` / `update-right-status` events

### Delete

- `CloseCurrentPane { confirm = false }`, `CloseCurrentTab { confirm = false }`, `QuitApplication`, `DetachDomain` (disconnect remote mux), `wezterm cli kill-pane --pane-id <id>`

## 4 Window & Pane Hierarchy

- **Workspaces** — named session groups (like tmux sessions)
- **Windows** — multiple OS windows (`Super-N`)
- **Tabs** — per-window (`Super-T`, navigate: `Super-Shift-[/]`, jump: `Super-[1-9]`)
- **Panes** — splits within a tab (horizontal/vertical); resize, zoom (toggle fullscreen within tab), rotate, move to new tab/window, focus-follows-mouse (optional)

## 5 Auxiliary Operations

Capabilities that don't map cleanly to resource CRUD — cross-cutting concerns at the input, navigation, and integration layers.

### Input Handling

- Key Bindings, Key Tables, Mouse Bindings, Kitty Keyboard Protocol, IME, Command Palette (see above)

### Image & Graphics

- iTerm2 image protocol (`wezterm imgcat`), Kitty graphics protocol (`image.nvim`), Sixel (experimental)

### Shell Integration

- OSC sequences emitted by shell (bash/zsh/fish integration scripts) enable semantic zone marking (prompt/command/output regions)
- `ScrollToPrompt` — jump between shell prompts in scrollback
- `pane:get_semantic_zones()` — access annotated zones from Lua
- `pane:get_user_vars()` — read variables set via `OSC 1337 ; SetUserVar`

### Hyperlinks

- Auto-detected from terminal output via configurable regex rules (`hyperlink_rules`); custom rules define patterns and target URL templates
- `OpenLinkAtMouseCursor` — open detected link in default browser
- `open-uri` event — intercept and handle link opening via Lua

### Notifications

- `window:toast_notification()` — desktop OS notification from Lua
- `bell` event; `audible_bell` / `visual_bell` config

### Scrollback & Search

- Configurable scrollback buffer size (`scrollback_lines`); navigate with mouse wheel, `Shift-PageUp/Down`
- Search Mode: `Ctrl-Shift-F`, regex or plain text
- Copy Mode: Vim-like navigation, visual/line/block selection, navigate by word/semantic zone/prompt boundary
- Quick Select Mode: `Ctrl-Shift-Space`, pattern-matches on-screen content (URLs, hashes, paths, custom regex) -> yank to clipboard without the mouse — directly addresses **yanking stdout**

## 6 Remote Connectivity

- **SSH**: built-in SSH client with native tab support (`wezterm ssh`); reads `~/.ssh/config`, enumerates hosts via `wezterm.enumerate_ssh_hosts()`; SSH multiplexer domain attaches remote mux over SSH
- **Multiplexer (MUX) domains**: local (Unix domain socket), remote SSH tunnel, remote TLS over TCP/IP (`tls_clients`/`tls_servers`); attach/detach domains programmatically
- **Other connections**: WSL domains (Windows Subsystem for Linux); serial ports for embedded/Arduino work (`wezterm serial`)

## 7 Lua API & Scripting

### Event System

WezTerm fires named events that Lua callbacks subscribe to via `wezterm.on(event, fn)`:

| Event | Trigger |
| --- | --- |
| `gui-startup` | On first GUI launch |
| `mux-startup` | On mux server start |
| `window-focus-changed` | Window gains or loses focus |
| `window-resized` | Window dimensions change |
| `window-config-reloaded` | Config file reloaded |
| `update-status` / `update-right-status` | Periodic; refresh status bar |
| `format-tab-title` | Render custom tab title |
| `format-window-title` | Render custom window title bar title |
| `open-uri` | Intercept hyperlink opening |
| `bell` | Terminal bell fired |
| `user-var-changed` | OSC user variable updated |
| `augment-command-palette` | Add custom entries to the Command Palette |

### Runtime Objects

- `Window` — get/set config overrides, status, dimensions, clipboard
- `Tab` — activate, rename, zoom, rotate panes
- `Pane` — read text, get process info, CWD, inject output, send text
- `MuxDomain` — attach/detach remote domains
- `wezterm.mux` — list/switch workspaces, spawn windows programmatically

### Utility Modules

- `wezterm.time` — `now()`, `call_after(ms, fn)`, `parse()`, `sun_times()` (sunrise/sunset)
- `wezterm.color` — color math: `darken()`, `lighten()`, `complement()`, `gradient()`, `extract_colors_from_image()`
- `wezterm.serde` — JSON, TOML, YAML encode/decode
- `wezterm.url` — parse and manipulate URLs
- `wezterm.procinfo` — inspect running processes by PID
- `wezterm.gui` — enumerate GPUs, screens, and GUI windows; get OS appearance (light/dark mode)
- `wezterm.run_child_process{}` — execute shell commands from config
- `wezterm.background_child_process{}` — fire-and-forget subprocess
- `wezterm.emit(event, ...)` — programmatically fire custom events
- `wezterm.battery_info()` — read battery state (useful for status bar)
- `wezterm.hostname()` — current machine hostname (useful for per-host config)

### Plugin System

- Install via `wezterm.plugin.require('https://github.com/...')`
- Auto-update with `wezterm.plugin.update_all()`

## 8 Appearance & Theming

- **Tab Bar**: position top/bottom; fancy or retro style; fully custom Lua-rendered content (icons, colors, process name, CWD); left/right live-updating status areas
- **Window**: decorations (title bar, border, integrated buttons), padding, cursor style/blink rate, scrollbar

## 9 CLI Interface (`wezterm cli`)

External scripting/control of a running WezTerm instance from any shell or script.

- **Pane control**: `split-pane`, `activate-pane`, `activate-pane-direction`, `adjust-pane-size`, `zoom-pane`, `kill-pane`, `move-pane-to-new-tab`
- **Tab & window control**: `activate-tab`, `spawn` (open new tab/pane with a command), `set-tab-title`, `set-window-title`, `rename-workspace`
- **Data access**: `get-text --pane-id <id>` (dump visible pane content, pipeable — useful for yanking stdout), `send-text --pane-id <id>` (inject text), `list` (enumerate windows/tabs/panes with IDs), `list-clients` (connected mux clients)

## 10 Neovim Integration

- **Protocol support**: Kitty keyboard protocol -> Neovim 0.10+ key disambiguation; Kitty graphics protocol -> `image.nvim` inline rendering; true color -> exact colorscheme rendering; undercurl support -> LSP diagnostic styling
- **Pane navigation**: `smart-splits.nvim` (seamless `Ctrl-h/j/k/l` across Neovim splits and WezTerm panes); `wezterm-config.nvim` (interact with WezTerm config from inside Neovim)
- **Stdout yanking workflow**:
  - Option A — Quick Select (`Ctrl-Shift-Space`): pattern-match any on-screen token to clipboard, no Neovim required
  - Option B — Copy Mode: Vim-motion navigation into scrollback, visual selection, yank to system clipboard
  - Option C — `wezterm cli get-text --pane-id <id>`: dump any pane's content to stdout, fully scriptable

## 11 Plugin Ecosystem (Community)

Community plugins are Lua modules installed via `wezterm.plugin.require(url)`.

- **Session management**: `resurrect.wezterm` (save/restore windows, tabs, panes across restarts), `abidibo/wezterm-sessions`, `srackham/tabsets.wezterm` (named tab sets)
- **Workspace switching**: `smart_workspace_switcher.wezterm` (fuzzy + zoxide), `mikkasendke/sessionizer.wezterm` (open Git repos as workspaces, like tmux-sessionizer), `workspace-picker.wezterm`, `wsinit.wezterm` (structured workspace init)
- **UI enhancements**: `tabline.wez` (retro tab bar, lualine.nvim-style config), `bar.wezterm`, `wezterm-cmdpicker` (command palette fuzzy picker)
- **Keybinding & pane utilities**: `modal.wezterm` (Vim-like modal keybindings), `wez-pain-control` (tmux-pain-control-style), `pivot_panes.wezterm` (toggle pane orientation), `stack.wez` (stacked pane mode), `quick_domains.wezterm` (fast SSH domain search/attach)
- **AI integration**: `ai-helper.wezterm` (natural language -> CLI command via LM Studio/Gemini), `wezterm-quota-limit` (Claude API usage in status bar), `wezterm-agent-deck` (monitors AI coding agents, status in tabs)

## Platform Notes (Arch Linux)

- Available in `extra` repo: `pacman -S wezterm` (may lag behind upstream)
- AUR: `wezterm-git` — tracks `HEAD`; recommended for latest Kitty keyboard / Neovim protocol support
- Config path: `~/.config/wezterm/wezterm.lua`

## Useful Resources

- [Official Documentation](https://wezterm.org/)
- [Feature List](https://wezterm.org/features.html)
- [Full Lua Config Reference](https://wezterm.org/config/lua/general.html)
- [Color Schemes Browser](https://wezterm.org/colorschemes/index.html)
- [Awesome WezTerm (Plugin Registry)](https://github.com/michaelbrusegard/awesome-wezterm)
- Source repository: https://github.com/wezterm/wezterm
- Arch Linux: `extra/wezterm` · AUR: `wezterm-git`
