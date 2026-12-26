---
title: そもそも`cat`すら使いこなせていない!?
genre: linux
---

|コマンド|意味|
|---|---|
|`cat -n`|数字をふる|
|`cat -b`|空行以外に数字を振る|
|`cat -s`|連続した空行を1行の空白にする|
|`cat -E`|行末を`$`で表す|
|`cat -T`|`Tab`キーを`^\|`に|


## `cat -n` せめて数字は振ろう
数字を振ることで、ChatGPTに投げるときに "o行目を修正して"などとコミュニケーションがしやすくなる。
また、エラーコードには大抵、
> 何行目の何列目(何列目)で起きてます

という
```
$ cat -n example.txt

1 Hello World!
2 ¡Hola mundo!
3 Bonjour monde!
```
## 空欄が目立つファイルなら `cat -b`で
```
$ cat -n example.txt

1 Hello World!
2 ¡Hola mundo!


3 Bonjour monde!

4 こんにちは世界！
```

# 列番号の表示方法をカスタマイズする`nl` 

# チラ見コマンド3つ
## 最初の方をチラ見する`head`
## 最後の方をチラ見する`tail`(`tailf`)

# vi / vim / Neovim

---

## 1 エディタ比較

### Summary Table

| Feature               | vi         | vim                 | nvim                                  |
| --------------------- | ---------- | ------------------- | ------------------------------------- |
| Released              | 1976       | 1991                | 2014                                  |
| Syntax Highlighting   | No         | Yes                 | Yes                                   |
| Undo Tree             | Very basic | Multi-level         | Full tree                             |
| Plugins               | No         | Vimscript-based     | Async, Lua, msgpack                   |
| GUI support           | No         | Yes (gVim)          | External GUI frontends                |
| Language Server (LSP) | No         | Limited via plugins | Built-in support                      |
| Script Language       | None       | Vimscript           | Lua (preferred), Vimscript-compatible |
| Async execution       | No         | Limited             | Native                                |

### Technical Differences

#### vi (Visual Editor)

- Original text editor on UNIX systems (1976)
- Developed by Bill Joy as part of BSD Unix
- Typically very minimal, lacks modern features
- Available by default on nearly every Unix-like system
- No syntax highlighting, no plugins, no undo tree
- Not standardized: `vi` on Linux might be a symlink to `vim -C` or BusyBox's vi
- **Use case:** Emergency or minimal environments

#### vim (Vi IMproved)

- Developed by Bram Moolenaar, started in 1991
- A superset of vi — all vi commands work in vim
- Adds: multiple undo/redo, syntax highlighting, split windows, tabs, `.vimrc`, plugins (`.vim` scripts)
- Backward compatible with vi using `vim -C`
- **Use case:** General-purpose modern terminal text editing

#### nvim (Neovim)

- A modern fork of vim started in 2014
- Goals: refactor legacy codebase, improve extensibility, async job control, UI separation
- Built-in LSP client, native tree-sitter support, Lua scripting, async & remote plugins
- UI is decoupled: GUIs/TUI frontends interact over msgpack RPC API
- Config: `~/.config/nvim/init.lua`
- **Use case:** Modern power users and developers needing a fast, extensible editor

---

## 2 Neovim 実践コマンド集

### バッファ一覧 (Drafts)

```vim
:ls        " List all buffers
:buffers   " Alternative command
:files     " Another alternative
```

### キーマップ一覧 (Remaps)

```vim
:map               " Show all mappings
:nmap              " Show normal mode mappings
:imap              " Show insert mode mappings
:vmap              " Show visual mode mappings
:verbose map <key> " Show detailed info about a specific mapping
```

### init.lua に追加するキーバインド例

```lua
vim.keymap.set("n", "<leader>ps", ":PackerSync<CR>", { desc = "Packer Sync" })
vim.keymap.set("n", "<leader>mp", ":MarkdownPreview<CR>", { desc = "Markdown Preview" })
```

### `~/.local/share/nvim/` について

Neovim がユーザーデータを保存する場所。

| パス                              | 用途                      |
| --------------------------------- | ------------------------- |
| `~/.local/share/nvim/site/pack/`  | Plugin installations      |
| `~/.local/share/nvim/log/`        | Log files                 |
| `~/.local/share/nvim/swap/`       | Swap files                |

```bash
# Check log files
ls ~/.local/share/nvim/log/

# Or within Neovim:
:echo stdpath('log')
```

### バックグラウンドプロセスの出力を Neovim に混入させない

```bash
nohup some_command > /dev/null 2>&1 &
some_command > ~/background.log 2>&1 &
```

stdout と stderr の両方をリダイレクトすることで、Neovim の表示に干渉しなくなる。

---

## 3 Neovim 設定リファレンス

### Contents

1. Overview
2. Directory Structure
3. Core Configuration (`init.lua`)
4. Plugin Management
5. Key Mappings
6. LSP & Autocompletion
7. File Navigation & Search
8. UI & Appearance
9. Workflow Patterns
10. Troubleshooting

---

### 3-1. Overview

Neovim is a refactored, extensible fork of Vim, designed for modern development workflows. Unlike Vim, Neovim supports Lua as a first-class scripting language, enabling highly structured and maintainable configurations.

> **Philosophy:** Prefer explicit configuration over magic. Every plugin and every mapping should have a documented reason for existing.

---

### 3-2. Directory Structure

Neovim resolves configuration from `~/.config/nvim/`. The structure follows the standard Lua module convention:

```bash
~/.config/nvim/
├── init.lua                  # Entry point — loads all modules
└── lua/
    ├── core/
    │   ├── options.lua       # Editor options (tabstop, relativenumber, etc.)
    │   ├── keymaps.lua       # Global key mappings
    │   └── autocmds.lua      # Auto-commands
    ├── plugins/
    │   ├── init.lua          # Plugin list (lazy.nvim spec)
    │   ├── lsp.lua           # LSP configuration
    │   ├── cmp.lua           # Autocompletion
    │   ├── telescope.lua     # Fuzzy finder
    │   ├── treesitter.lua    # Syntax highlighting
    │   └── ui.lua            # Theme, statusline, etc.
    └── utils/
        └── helpers.lua       # Shared utility functions
```

Each module is loaded explicitly from `init.lua`:

```lua
require("core.options")
require("core.keymaps")
require("core.autocmds")
require("plugins")
```

---

### 3-3. Core Configuration (`init.lua`)

#### Editor Options (`lua/core/options.lua`)

```lua
local opt = vim.opt

-- Indentation
opt.tabstop = 2
opt.shiftwidth = 2
opt.expandtab = true
opt.smartindent = true

-- UI
opt.number = true
opt.relativenumber = true
opt.cursorline = true
opt.signcolumn = "yes"
opt.scrolloff = 8
opt.wrap = false

-- Search
opt.ignorecase = true
opt.smartcase = true
opt.hlsearch = false
opt.incsearch = true

-- Performance
opt.updatetime = 250
opt.timeoutlen = 300

-- Files
opt.undofile = true
opt.swapfile = false
opt.backup = false
```

#### Auto-commands (`lua/core/autocmds.lua`)

```lua
local augroup = vim.api.nvim_create_augroup
local autocmd = vim.api.nvim_create_autocmd

-- Highlight on yank
autocmd("TextYankPost", {
  group = augroup("YankHighlight", { clear = true }),
  callback = function()
    vim.highlight.on_yank()
  end,
})

-- Remove trailing whitespace on save
autocmd("BufWritePre", {
  group = augroup("TrimWhitespace", { clear = true }),
  pattern = "*",
  command = "%s/\\s\\+$//e",
})
```

---

### 3-4. Plugin Management

#### Plugin Manager: `lazy.nvim`

`lazy.nvim` supports lazy-loading by event, filetype, or command, significantly reducing startup time.

**Bootstrap snippet** (top of `init.lua`):

```lua
local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.loop.fs_stat(lazypath) then
  vim.fn.system({
    "git", "clone", "--filter=blob:none",
    "https://github.com/folke/lazy.nvim.git",
    "--branch=stable", lazypath,
  })
end
vim.opt.rtp:prepend(lazypath)

require("lazy").setup("plugins")
```

#### Plugin Inventory

| Category        | Plugin                            | Purpose                                 |
| --------------- | --------------------------------- | --------------------------------------- |
| Package manager | `folke/lazy.nvim`                 | Plugin management with lazy-loading     |
| LSP             | `neovim/nvim-lspconfig`           | Language Server Protocol client config  |
| LSP installer   | `williamboman/mason.nvim`         | Manage LSP servers, linters, formatters |
| Completion      | `hrsh7th/nvim-cmp`                | Autocompletion engine                   |
| Snippets        | `L3MON4D3/LuaSnip`                | Snippet engine                          |
| Syntax          | `nvim-treesitter/nvim-treesitter` | AST-based syntax highlighting           |
| Finder          | `nvim-telescope/telescope.nvim`   | Fuzzy finder across files, buffers, LSP |
| File tree       | `nvim-tree/nvim-tree.lua`         | Sidebar file explorer                   |
| Git             | `lewis6991/gitsigns.nvim`         | Inline git blame and hunk navigation    |
| Status line     | `nvim-lualine/lualine.nvim`       | Configurable statusline                 |
| Theme           | `folke/tokyonight.nvim`           | Color scheme                            |
| Comments        | `numToStr/Comment.nvim`           | Smart comment toggling (`gcc`, `gc`)    |
| Autopairs       | `windwp/nvim-autopairs`           | Auto-close brackets and quotes          |

---

### 3-5. Key Mappings

- **Leader key:** `<Space>`
- Mappings are defined in `lua/core/keymaps.lua`
- All mappings use `{ noremap = true, silent = true }` by default

```lua
local map = vim.keymap.set
vim.g.mapleader = " "
```

#### Navigation

| Mode   | Mapping                     | Action                           |
| ------ | --------------------------- | -------------------------------- |
| Normal | `<leader>e`                 | Toggle file explorer (nvim-tree) |
| Normal | `<C-h/j/k/l>`               | Move between splits              |
| Normal | `<leader>bn` / `<leader>bp` | Next / previous buffer           |
| Normal | `<leader>bd`                | Delete (close) current buffer    |

#### Search (Telescope)

| Mode   | Mapping      | Action                        |
| ------ | ------------ | ----------------------------- |
| Normal | `<leader>ff` | Find files                    |
| Normal | `<leader>fg` | Live grep (search in content) |
| Normal | `<leader>fb` | Browse open buffers           |
| Normal | `<leader>fh` | Search help tags              |

#### LSP

| Mode   | Mapping      | Action                             |
| ------ | ------------ | ---------------------------------- |
| Normal | `gd`         | Go to definition                   |
| Normal | `gr`         | Show references                    |
| Normal | `K`          | Hover documentation                |
| Normal | `<leader>rn` | Rename symbol                      |
| Normal | `<leader>ca` | Code action                        |
| Normal | `[d` / `]d`  | Jump to previous / next diagnostic |

#### Git

| Mode   | Mapping      | Action               |
| ------ | ------------ | -------------------- |
| Normal | `<leader>gh` | Preview hunk         |
| Normal | `<leader>gb` | Toggle inline blame  |
| Normal | `]h` / `[h`  | Next / previous hunk |

---

### 3-6. LSP & Autocompletion

#### Mason + nvim-lspconfig

```lua
require("mason").setup()
require("mason-lspconfig").setup({
  ensure_installed = {
    "lua_ls",        -- Lua
    "ts_ls",         -- TypeScript / JavaScript
    "pyright",       -- Python
    "rust_analyzer",
  },
  automatic_installation = true,
})
```

#### On-Attach Function

```lua
local on_attach = function(_, bufnr)
  local map = function(keys, func)
    vim.keymap.set("n", keys, func, { buffer = bufnr, silent = true })
  end
  map("gd", vim.lsp.buf.definition)
  map("gr", require("telescope.builtin").lsp_references)
  map("K",  vim.lsp.buf.hover)
  map("<leader>rn", vim.lsp.buf.rename)
  map("<leader>ca", vim.lsp.buf.code_action)
end
```

#### Completion Sources (nvim-cmp)

```lua
sources = cmp.config.sources({
  { name = "nvim_lsp" },   -- LSP completions
  { name = "luasnip" },    -- Snippet completions
  { name = "buffer" },     -- Words from current buffer
  { name = "path" },       -- Filesystem paths
})
```

---

### 3-7. File Navigation & Search

#### Telescope

```lua
require("telescope").setup({
  defaults = {
    file_ignore_patterns = { "node_modules", ".git", "dist" },
    layout_strategy = "horizontal",
    sorting_strategy = "ascending",
  },
})
```

#### nvim-tree

```lua
require("nvim-tree").setup({
  sync_root_with_cwd = true,
  update_focused_file = { enable = true },
  view = { width = 30 },
  renderer = { group_empty = true },
})
```

---

### 3-8. UI & Appearance

#### Color Scheme

```lua
require("tokyonight").setup({
  style = "storm",
  transparent = false,
  terminal_colors = true,
})
vim.cmd("colorscheme tokyonight")
```

#### Statusline (lualine)

```lua
require("lualine").setup({
  options = {
    theme = "tokyonight",
    component_separators = "|",
    section_separators = "",
  },
  sections = {
    lualine_a = { "mode" },
    lualine_b = { "branch", "diff", "diagnostics" },
    lualine_c = { "filename" },
    lualine_x = { "encoding", "filetype" },
    lualine_y = { "progress" },
    lualine_z = { "location" },
  },
})
```

---

### 3-9. Workflow Patterns

#### Opening a Project

1. Navigate to project root in terminal
2. Run `nvim .` — nvim-tree opens automatically
3. Use `<leader>ff` to fuzzy-find the entry file
4. LSP attaches automatically upon buffer open

#### Code Navigation Flow

```
gd           →  definition
K            →  hover docs
gr           →  references (in Telescope)
<leader>rn   →  rename across project
```

#### Git Workflow

- Use `<leader>gb` to toggle inline blame per line
- Use `]h` / `[h` to step through changed hunks
- Run `:Git` (fugitive) or use a terminal split for `git commit`

---

### 3-10. Troubleshooting

| Symptom              | Likely Cause                 | Resolution                               |
| -------------------- | ---------------------------- | ---------------------------------------- |
| LSP not attaching    | Server not installed         | Run `:Mason` and install the server      |
| No completions       | `nvim-cmp` source missing    | Check `sources` in `cmp.lua`             |
| Slow startup         | Heavy plugin on `VimEnter`   | Add `event = "BufReadPost"` to lazy-load |
| Treesitter errors    | Parser not installed         | Run `:TSInstall <lang>`                  |
| Key mapping conflict | Duplicate `<leader>` binding | Search with `:verbose map <leader>x`     |

---

## 4 init.lua 逐行解説

### Line 1: Leader Key

```lua
vim.g.mapleader = " "
```

Sets the leader key to space. The leader key is used as a prefix for custom key mappings.

### Line 2: Theme Color Variable

```lua
local bg_color = os.getenv("COLOR_BG_LIGHTER") or "#444444"
```

Retrieves background color from environment variable `COLOR_BG_LIGHTER`, defaulting to `#444444` (dark gray) if not set.

### Lines 3-7: Core Editor Settings

```lua
vim.cmd("syntax on")
vim.o.clipboard = "unnamedplus"
vim.o.number = true
vim.o.relativenumber = true
vim.o.termguicolors = true
```

- Line 3: Enables syntax highlighting for all file types
- Line 4: Uses system clipboard for yank/paste operations
- Line 5: Shows absolute line numbers
- Line 6: Shows relative line numbers (distance from current line)
- Line 7: Enables 24-bit RGB color support in terminal

### Lines 8-10: Indentation Settings

```lua
vim.opt.tabstop = 2
vim.opt.shiftwidth = 2
vim.opt.expandtab = true
```

- Line 8: Tab character displays as 2 spaces
- Line 9: Indentation commands use 2 spaces
- Line 10: Converts tabs to spaces

### Line 11: Background Color

```lua
vim.api.nvim_set_hl(0, "Normal", { bg = bg_color })
```

Sets the normal text background color to the value from line 2.

### Lines 12-13: Markdown Preview Settings

```lua
vim.g.mkdp_auto_close = 1
vim.g.mkdp_browser = "chromium"
```

- Line 12: Markdown preview auto-closes when buffer closes
- Line 13: Sets Chromium as the browser for markdown preview

### Lines 14-18: NERDTree Auto-Open

```lua
vim.api.nvim_create_autocmd("VimEnter", {
  callback = function()
    vim.cmd("NERDTree")
  end,
})
```

Automatically opens NERDTree file explorer when Vim starts.

### Lines 19-27: Auto-Quit When Only NERDTree Remains

```lua
vim.api.nvim_create_autocmd("BufEnter", {
  callback = function()
    local buffers = vim.fn.getbufinfo({ buflisted = 1 })
    local tabs = vim.fn.tabpagenr("$")
    if #buffers == 1 and vim.bo.filetype == "nerdtree" and tabs == 1 then
      vim.cmd("quit")
    end
  end,
})
```

- Line 21: Gets list of all listed buffers
- Line 22: Gets total number of tabs
- Line 23-24: Quits Vim if only NERDTree buffer remains in single tab

### Lines 28-35: Auto-Focus Main Window

```lua
vim.api.nvim_create_autocmd("FileType", {
  pattern = "nerdtree",
  callback = function()
    vim.defer_fn(function()
      vim.cmd("wincmd l")
    end, 10)
  end,
})
```

- Line 29: Triggers when NERDTree buffer opens
- Line 31-33: After 10ms delay, moves cursor to window on the right (main editor)

### Lines 36-52: Close Vim When Only NERDTree Windows Remain

```lua
vim.api.nvim_create_autocmd("BufDelete", {
  callback = function()
    local wins = vim.api.nvim_list_wins()
    local nerdtree_only = true
    for _, win in ipairs(wins) do
      local buf = vim.api.nvim_win_get_buf(win)
      local ft = vim.api.nvim_buf_get_option(buf, "filetype")
      if ft ~= "nerdtree" then
        nerdtree_only = false
        break
      end
    end
    if nerdtree_only then
      vim.cmd("quit")
    end
  end,
})
```

- Line 38: Gets all window IDs
- Line 39: Assumes only NERDTree windows exist
- Line 40-47: Checks each window; if any non-NERDTree window found, sets flag to false
- Line 48-50: Quits Vim if only NERDTree windows remain

### Lines 53-54: Home/End Key Mappings

```lua
vim.keymap.set({ "n", "i", "v" }, "<C-a>", "<Home>", { noremap = true, silent = true, desc = "BOL" })
vim.keymap.set({ "n", "i", "v" }, "<C-e>", "<End>",  { noremap = true, silent = true, desc = "EOL" })
```

- Line 53: Maps Ctrl+A to jump to beginning of line (in normal, insert, visual modes)
- Line 54: Maps Ctrl+E to jump to end of line

### Lines 55-56: Telescope Key Mappings

```lua
vim.keymap.set("n", "<C-p>", ":Telescope find_files<CR>", { noremap = true, silent = true })
vim.keymap.set("n", "<C-f>", ":Telescope live_grep<CR>", { noremap = true, silent = true })
```

- Line 55: Ctrl+P opens fuzzy file finder
- Line 56: Ctrl+F opens live grep search

### Line 57: Exit Insert Mode

```lua
vim.keymap.set("i", "<M-g>", "<Esc>", { noremap = true, silent = true, desc = "Exit insert mode" })
```

Maps Alt+G to exit insert mode (alternative to Esc).

### Lines 58-76: Terminal Toggle Function

```lua
vim.keymap.set("n", "<D-\\>", function()
  for _, buf in ipairs(vim.api.nvim_list_bufs()) do
    if vim.bo[buf].buftype == "terminal" then
      local wins = vim.fn.win_findbuf(buf)
      if #wins > 0 then
        vim.api.nvim_win_close(wins[1], true)
        return
      else
        vim.cmd("botright 15split")
        vim.api.nvim_win_set_buf(0, buf)
        vim.cmd("startinsert")
        return
      end
    end
  end
  vim.cmd("botright 15split")
  vim.cmd("terminal")
  vim.cmd("startinsert")
end, { noremap = true, silent = true, desc = "Toggle terminal" })
```

- Line 58: Maps Super+\ to toggle terminal
- Line 59-72: Checks for existing terminal buffer
- Line 62-64: If terminal visible, closes it
- Line 66-70: If terminal exists but hidden, shows it in 15-line bottom split
- Line 73-75: If no terminal exists, creates new one in bottom split

### Line 77: Exit Terminal Mode

```lua
vim.keymap.set("t", "<Esc>", [[<C-\><C-n>]], { noremap = true, silent = true })
```

Maps Esc to exit terminal mode and return to normal mode.

### Lines 78-81: Window Navigation (Normal Mode)

```lua
vim.keymap.set("n", "<D-h>", "<C-w>h", { noremap = true, silent = true })
vim.keymap.set("n", "<D-j>", "<C-w>j", { noremap = true, silent = true })
vim.keymap.set("n", "<D-k>", "<C-w>k", { noremap = true, silent = true })
vim.keymap.set("n", "<D-l>", "<C-w>l", { noremap = true, silent = true })
```

Maps Super+h/j/k/l to move between windows (left/down/up/right) in normal mode.

### Lines 82-85: Window Navigation (Terminal Mode)

```lua
vim.keymap.set("t", "<D-h>", [[<C-\><C-n><C-w>h]], { noremap = true, silent = true })
vim.keymap.set("t", "<D-j>", [[<C-\><C-n><C-w>j]], { noremap = true, silent = true })
vim.keymap.set("t", "<D-k>", [[<C-\><C-n><C-w>k]], { noremap = true, silent = true })
vim.keymap.set("t", "<D-l>", [[<C-\><C-n><C-w>l]], { noremap = true, silent = true })
```

Same window navigation from terminal mode (exits terminal mode first, then navigates).

### Lines 86-95: Lazy.nvim Bootstrap

```lua
local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.uv.fs_stat(lazypath) then
  vim.fn.system({
    "git", "clone", "--filter=blob:none",
    "https://github.com/folke/lazy.nvim.git",
    "--branch=stable",
    lazypath,
  })
end
vim.opt.rtp:prepend(lazypath)
```

- Line 86: Sets path where lazy.nvim will be installed
- Line 87-94: If lazy.nvim not installed, clones it from GitHub
- Line 95: Adds lazy.nvim to runtime path

### Lines 96-224: Plugin Configuration

#### Lines 97-98: Core Plugins

```lua
{ "tpope/vim-fugitive" },
{ "preservim/nerdtree" },
```

- Line 97: Installs vim-fugitive for Git integration
- Line 98: Installs NERDTree file explorer

#### Lines 99-105: Telescope Fuzzy Finder

```lua
{ "nvim-lua/plenary.nvim" },
{
  "nvim-telescope/telescope.nvim",
  tag = "0.1.8",
  dependencies = { "nvim-lua/plenary.nvim" },
  cmd = "Telescope",
},
```

- Line 99: Installs plenary.nvim (required dependency)
- Line 100-105: Installs Telescope v0.1.8, loads only when Telescope command is used

#### Lines 106-110: Markdown Preview Plugin

```lua
{
  "iamcco/markdown-preview.nvim",
  ft = { "markdown" },
  build = "cd app && npm install",
},
```

- Line 107: Installs markdown-preview plugin
- Line 108: Loads only for markdown files
- Line 109: Runs npm install after installation

#### Lines 111-120: Treesitter Syntax Parser

```lua
{
  "nvim-treesitter/nvim-treesitter",
  build = ":TSUpdate",
  event = { "BufReadPost", "BufNewFile" },
  config = function()
    require("nvim-treesitter.configs").setup({
      highlight = { enable = true, additional_vim_regex_highlighting = false },
    })
  end,
},
```

- Line 112: Installs Treesitter for advanced syntax highlighting
- Line 113: Runs :TSUpdate after installation
- Line 114: Loads when reading/creating files
- Line 115-119: Configures to enable highlighting

#### Lines 121-139: LSP Configuration

```lua
{ "neovim/nvim-lspconfig" },
{
  "williamboman/mason.nvim",
  build = ":MasonUpdate",
  config = function()
    require("mason").setup()
  end,
},
{
  "williamboman/mason-lspconfig.nvim",
  dependencies = { "williamboman/mason.nvim", "neovim/nvim-lspconfig" },
  config = function()
    require("mason-lspconfig").setup()
    local lspconfig = require("lspconfig")
    if lspconfig.lua_ls then
      lspconfig.lua_ls.setup({})
    end
  end,
},
```

- Line 121: Installs base LSP configuration plugin
- Line 122-128: Installs Mason for managing LSP servers
- Line 129-139: Installs bridge between Mason and lspconfig, configures lua_ls if available

#### Lines 140-192: Completion Plugin Stack

```lua
{
  "hrsh7th/nvim-cmp",
  event = "InsertEnter",
  dependencies = {
    "hrsh7th/cmp-nvim-lsp",
    "hrsh7th/cmp-path",
    "hrsh7th/cmp-cmdline",
    "saadparwaiz1/cmp_luasnip",
    "L3MON4D3/LuaSnip",
  },
  config = function()
    local cmp = require("cmp")
    local luasnip = require("luasnip")
    cmp.setup({
      snippet = {
        expand = function(args)
          luasnip.lsp_expand(args.body)
        end,
      },
      mapping = cmp.mapping.preset.insert({
        ["<C-Space>"] = cmp.mapping.complete(),
        ["<CR>"] = cmp.mapping.confirm({ select = true }),
        ["<Tab>"] = cmp.mapping(function(fallback)
          if cmp.visible() then
            cmp.select_next_item()
          elseif luasnip.expand_or_jumpable() then
            luasnip.expand_or_jump()
          else
            fallback()
          end
        end, { "i", "s" }),
        ["<S-Tab>"] = cmp.mapping(function(fallback)
          if cmp.visible() then
            cmp.select_prev_item()
          elseif luasnip.jumpable(-1) then
            luasnip.jump(-1)
          else
            fallback()
          end
        end, { "i", "s" }),
      }),
      sources = cmp.config.sources({
        { name = "nvim_lsp" },
        { name = "luasnip" },
        { name = "path" },
      }),
    })
    cmp.setup.cmdline(":", {
      mapping = cmp.mapping.preset.cmdline(),
      sources = cmp.config.sources({ { name = "path" } }, { { name = "cmdline" } }),
    })
  end,
},
```

- Line 141: Installs nvim-cmp autocompletion engine
- Line 142: Loads when entering insert mode
- Line 143-149: Declares completion source dependencies
- Line 154-158: Sets up snippet expansion with LuaSnip
- Line 159-180: Key mappings (Ctrl+Space for manual trigger, Enter to confirm, Tab/Shift+Tab for navigation)
- Line 181-185: Completion sources (LSP, snippets, file paths)
- Line 187-190: Command-line completion setup

#### Lines 193-219: AI Assistant Plugin (Disabled)

```lua
{
  "yetone/avante.nvim",
  enabled = false,
  event = "VeryLazy",
  version = false,
  build = "make",
  dependencies = {
    "MunifTanjim/nui.nvim",
    "nvim-lua/plenary.nvim",
    "stevearc/dressing.nvim",
    "nvim-treesitter/nvim-treesitter",
    "hrsh7th/nvim-cmp",
  },
  opts = function()
    return {
      provider = "claude",
      providers = {
        claude = {
          model = os.getenv("AVANTE_CLAUDE_MODEL") or "claude-sonnet-4-6",
        },
      },
      behaviour = {
        auto_suggestions = false,
      },
    }
  end,
},
```

- Line 194: Installs Avante AI assistant plugin
- Line 195: Currently disabled
- Line 198: Runs make command after installation
- Line 199-205: Declares dependencies
- Line 206-218: Config with Claude provider, model from environment variable, auto-suggestions disabled

#### Lines 220-224: Lazy.nvim Options

```lua
}, {
  lockfile = vim.fn.stdpath("config") .. "/lazy-lock.json",
  checker = { enabled = true, notify = false },
  change_detection = { notify = false },
})
```

- Line 221: Sets lockfile location for reproducible plugin versions
- Line 222: Enables update checker but disables notifications
- Line 223: Disables change detection notifications

---
title: "エンジニアなら文章はnanoで書こう"
emoji: ""
type: "tech" # tech: 技術記事 / idea: アイデア
topics: ['nano', 'vi', 'vim', 'emacs']
published: false
---

# 元々こっちが正統派！
「文書エディタ」と聞くと、多くの人はMicrosoft Wordやデバイスに元から入っているメモアプリを想像するかもしれません。しかし、これらはごく最近にできたものです。
元々は**CLI**(真っ黒な画面に白い文字でコードを書くソフト)で文章を書いたり編集したりしていました。それらは、[ビル・ゲイツ](https://en.wikipedia.org/wiki/Bill_Gates)が**GUI**を広めたことであまり使われなくなってしまいました。
:::message
### GUIとは...
マウスでアイコンをクリックするだけでコンピュータを使えるようにしたもの。これによって誰でも直感的にコンピュータを操作できるようになり、PCが世界中に広まるきっかけとなった。
:::
# マウスでは高速化に限界がある
**GUI**は、僕が撲滅運動を行なっている**マウスの使用を前提としています**。
それに対し、**CLIは全てキーボードだけで全てが完結**します。
つまり、慣れてしまえば**CLIエディタが最も高速化を実現できる**のです。

# nanoより始めよ
CLIエディタには様々な種類があります。どれを勉強したらいいでしょうか。
どれも非常に便利なツールなだけあって、多くは一朝一夕でマスターできる易度ではありません。

そこで、まずはnanoをマスターすることを強くお勧めします。理由は以下の通りです。
1. トップクラスにわかりやすいから
2. GNUが開発しており、Gitなど現在でも頻繁に使用機会があるから
### トップクラスにわかりやすい
最短**1時間でフルキーボード操作を実現可能**です。

### GNUが開発しており、様々なところで使われている
GNUとは、LinuxというOSを作っている、いわばソフトウェアエンジニアリング界の権威であり覇王です。

# 見よ！この美しきショートカットキー達を！
### ファイル関連
|ショートカット|機能|由来・覚え方|
|---|---|---|
|Ctrl+S|「上書き保存」|'**S**ave'の略|
|Ctrl+O|「名前をつけて保存」|'**O**ffer a new file'の略|
|Ctrl+R|Insert a file into current one|
|Ctrl+X|nanoを出る|'**Ex**it'の略|

### テキストの編集
|ショートカット|機能|由来・覚え方|
|---|---|---|
|Ctrl+K|Cut current line into cutbuffer
|Alt+6|Copy current line into cutbuffer
|`Ctrl`+`U`|Paste contents of cutbuffer

|Ctrl+]|Complete current word|
|Alt+3|Comment/uncomment line/region|
### 操作の取り消し・取り消しのやり直し
|ショートカット|機能|由来・覚え方|
|---|---|---|
|Alt+U|取り消し|'**U**ndo'の略|
|Alt+E|取り消しのやり直し|'R**e**do'の略？|

### 検索と置換
|ショートカット|機能|由来・覚え方|
|---|---|---|
|Ctrl+F|前方向に検索する|
|Ctrl+B|後ろ方向に検索する|
|Alt+B|Find next occurrence backward
|Alt+F|Find next occurrence forward|
|Alt+R|Start a replacing session|

### 削除
Ctrl+H	Delete character before cursor      
Ctrl+D	Delete character under cursor
Alt+Bsp	Delete word to the left
Ctrl+Del   	Delete word to the right
Alt+Del	Delete current line

Operations
Ctrl+T   	Execute some command
Ctrl+T Ctrl+S	Run a spell check
Ctrl+T Ctrl+Y	Run a syntax check
Ctrl+T Ctrl+O  	Run a formatter
Tab	Indent marked region
Shift+Tab   	Unindent marked region
Ctrl+J	Justify paragraph or region
Alt+J	Justify entire buffer
Alt+:	Start/stop recording of macro      
Alt+;	Replay macro

### カーソル移動
|ショートカット|機能|由来・覚え方|
|---|---|---|
|<-|One character backward
|->|One character forward
|Ctrl+Left|One word backward
|Ctrl+Right|One word forward
|Ctrl+A|To start of line
|Ctrl+E|To end of line

|Ctrl+P|One line up
|Ctrl+N|One line down

|Ctrl+Up|To previous block
|Ctrl+Down|To next block

|Ctrl+Y|One page up
|Ctrl+V|One page down

|Alt+\ |To top of buffer|
|Alt+/|To end of buffer

Special movement
Alt+G    	Go to specified line
Alt+]	Go to complementary bracket
Alt+Up	Scroll viewport up
Alt+Down	Scroll viewport down
Alt+<	Switch to preceding buffer
Alt+>	Switch to succeeding buffer

Information
Ctrl+C   	Report cursor position
Alt+D	Report line/word/character counts
Ctrl+G	Display help text

Various
Alt+A	Turn the mark on/off
Alt+T     	Cut until end of buffer
Alt+V	Enter next keystroke verbatim
Alt+C	Turn constant position info on/off
Alt+N	Turn line numbers on/off
Alt+P	Turn visible whitespace on/off
Alt+S	Turn softwrapping on/off
Alt+X	Hide/unhide the help lines
Alt+Z	Hide/unhide the info bars
Ctrl+L	Refresh the screen

# 参考文献
https://www.nano-editor.org/


# editor and pager


## editor

# そもそも`cat`すら使いこなせていない!?


| コマンド     | 意味              |
| -------- | --------------- |
| `cat -n` | 数字をふる           |
| `cat -b` | 空行以外に数字を振る      |
| `cat -s` | 連続した空行を1行の空白にする |
| `cat -E` | 行末を`$`で表す       |
| `cat -T` | `Tab`キーを`^|`に   |


## `cat -n` せめて数字は振ろう


数字を振ることで、ChatGPTに投げるときに "o行目を修正して"などとコミュニケーションがしやすくなる。
また、エラーコードには大抵、

> 
>
> 何行目の何列目(何列目)で起きてます
>
>

という


```plain text
$ cat -n example.txt

1 Hello World!
2 ¡Hola mundo!
3 Bonjour monde!
```


## 空欄が目立つファイルなら `cat -b`で


```plain text
$ cat -n example.txt

1 Hello World!
2 ¡Hola mundo!


3 Bonjour monde!

4 こんにちは世界！
```


# 列番号の表示方法をカスタマイズする`nl`


# チラ見コマンド3つ


## 最初の方をチラ見する`head`


## 最後の方をチラ見する`tail`(`tailf`)

## ファイルの中から

## 拡張正規表現`egrep`
## 正規表現なしで `fgrep`

- Basic Regular Expressions
    
    通常の正規表現の基本的な機能を提供します。文字や文字クラス、繰り返し、アンカー（先頭や末尾を指定するための特殊な文字）などのパターンマッチングをサポートします。
    
    **.     ^ $     * + ?     |     (   )[   ]**
    
    ****これらの特殊文字を正規表現では、**「メタ文字」**と呼んでいます。
    
    - . (dot)
        
        **なんでもいい１文字**
        を表現することができます。
        
        - ex
            
            "c.t"
            
            "cat", "cut", "cot", etc.,
            
            not "c\nat".
            
    - ^ (caret)
        
        行の先頭
        
        - ex
            
            ```jsx
            ^Hello
            ```
            
            ```jsx
            Hello, world!
            ```
            
            but not 
            
            ```jsx
            Hi, Hello
            ```
            
    - $ (dollar)
        
        行の終わり
        
        "world!$" 
        
        "Hello, world!" but not "Hello, world! Hi".
        
    - ^   $
        
        ^thank you$
        
        とすると、thank youの文字だけのある行に合致します
        
    
    - *
        
        *の直前の文字がないか、直前の文字が１個以上連続するという意味
        
    - +
        
        +の場合は、*とは違い、最低でも１個は+の直前の文字がないといけません。
        
        後は、それが連続するという意味になります。
        
    - ?
        
        直前の文字がまったくないか、１つだけあるという意味
        
        単数形と複数形のどちらでも合致させたい場合
        
        is this regex just for english?lol
        
    
    - |
        
        | で区切られた文字列のいずれかの文字列が存在した時に、正規表現に合致したことになります。
        
    - [  ]
        
        [ ] で括られた中の文字は、その中のどれか１つに合致
        
        [ ] の中で \ の文字を指定した場合は、 \\ と記述しないと誤検索
        
    - (  )
        
        (じゃ)+ーん
        
        >検索できる文字列の例　じゃーん   じゃじゃーん   じゃじゃじゃーん
        
        この例では、( ) が使用されていますが、 + の直前の文字というのは、従来の１文字ではなく、( )に囲まれた部分の文字列になります。
        
        つまり、「じゃ」の１回以上の繰り返しということになる訳です。
        
- Extended Regular Expressions
    
    基本的な正規表現に加えて、さらに高度な機能を提供します。特に、グループ化、バックリファレンス（前にマッチした部分を後で参照するための仕組み）、複数のオプションの中からマッチさせる機能などが追加されています
    
- Perl-Compatible Regular Expressions; PCRE
    
    Perlの正規表現を拡張し、他のプログラミング言語やツールでも利用できるようにしたものです。PCREは非常に強力な機能を提供し、バックリファレンスや後方参照など、多くの高度なパターンマッチング機能をサポートしています。
    
- POSIX Regular Expressions
    
    POSIX（Portable Operating System Interface）規格に基づいて定義された正規表現です。主にUnix系のシステムで使用されます。基本的な正規表現に近い機能を提供しますが、POSIX拡張正規表現としてより強力な機能も存在します。

# regex


# 息をするように正規表現を


GitHub CopilotやChat-GPTの台頭により、生成AI(generative AI)をコーディングでも一般的に使われるようになった。筆者は、特に正規表現でAIを活用していた。しかし、生成AIに正規表現を作ってもらうことには以下のようなデメリットがある。

- どんな正規表現を作りたいかを言語化するのがそもそも面倒である。
- 案外想定外の挙動をすることが多い。
- 結局不安になって調べてしまう。

そこで、いっそ「Pythonエンジニア」を名乗るなら正規表現くらい覚えてしまおうと思って本記事の筆を取った。


# 


# 息をするように正規表現を
GitHub CopilotやChat-GPTの台頭により、生成AI(generative AI)をコーディングでも一般的に使われるようになった。筆者は、特に正規表現でAIを活用していた。しかし、生成AIに正規表現を作ってもらうことには以下のようなデメリットがある。
* どんな正規表現を作りたいかを言語化するのがそもそも面倒である。
* 案外想定外の挙動をすることが多い。
* 結局不安になって調べてしまう。

そこで、いっそ「Pythonエンジニア」を名乗るなら正規表現くらい覚えてしまおうと思って本記事の筆を取った。
