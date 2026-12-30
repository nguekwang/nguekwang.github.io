---
title: そもそも`cat`すら使いこなせていない!?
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

### 比較表

| 機能 | vi | vim | nvim |
| --------------------- | ---------- | ------------------- | ------------------------------------- |
| リリース年 | 1976 | 1991 | 2014 |
| シンタックスハイライト | なし | あり | あり |
| Undoツリー | ごく基本的 | 多段階 | 完全なツリー |
| プラグイン | なし | Vimscriptベース | 非同期、Lua、msgpack |
| GUI対応 | なし | あり（gVim） | 外部GUIフロントエンド |
| 言語サーバー（LSP） | なし | プラグインにより限定的 | 組み込みでサポート |
| スクリプト言語 | なし | Vimscript | Lua（推奨）、Vimscript互換 |
| 非同期実行 | なし | 限定的 | ネイティブ |

### 技術的な違い

#### vi（Visual Editor）

- UNIXシステム上の元祖テキストエディタ（1976年）
- BSD Unixの一部としてBill Joyが開発
- 一般にきわめてミニマルであり、現代的な機能を欠く
- ほぼすべてのUnix系システムで標準で利用可能
- シンタックスハイライト、プラグイン、Undoツリーはいずれもない
- 標準化されていない。Linux上の`vi`は、`vim -C`やBusyBoxのviへのシンボリックリンクである場合がある
- **用途**：緊急時や最小構成の環境

#### vim（Vi IMproved）

- Bram Moolenaarが開発し、1991年に開発が始まった
- viの上位互換であり、viのコマンドはすべてvimでも動作する
- 追加機能：多段階のUndo/Redo、シンタックスハイライト、ウィンドウ分割、タブ、`.vimrc`、プラグイン（`.vim`スクリプト）
- `vim -C`を使用することでviとの後方互換性を保つ
- **用途**：汎用的な現代のターミナル上でのテキスト編集

#### nvim（Neovim）

- 2014年に始まったvimの現代的なフォーク
- 目標：レガシーなコードベースのリファクタリング、拡張性の向上、非同期ジョブ制御、UIの分離
- LSPクライアントの組み込み、tree-sitterのネイティブサポート、Luaによるスクリプティング、非同期プラグインおよびリモートプラグイン
- UIは分離されており、GUI/TUIフロントエンドはmsgpack RPC APIを介して連携する
- 設定ファイル：`~/.config/nvim/init.lua`
- **用途**：高速で拡張性の高いエディタを必要とする現代のパワーユーザーや開発者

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
| `~/.local/share/nvim/site/pack/`  | プラグインのインストール先 |
| `~/.local/share/nvim/log/`        | ログファイル |
| `~/.local/share/nvim/swap/`       | スワップファイル |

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

### 目次

1. 概要
2. ディレクトリ構成
3. コア設定（`init.lua`）
4. プラグイン管理
5. キーマッピング
6. LSPと自動補完
7. ファイルナビゲーションと検索
8. UIと外観
9. ワークフローのパターン
10. トラブルシューティング

---

### 3-1. 概要

NeovimはVimをリファクタリングした拡張可能なフォークであり、現代的な開発ワークフロー向けに設計されている。Vimとは異なり、NeovimはLuaを第一級のスクリプト言語としてサポートしており、高度に構造化された保守しやすい設定を可能にする。

> **基本理念**：暗黙の挙動よりも明示的な設定を優先する。すべてのプラグインとすべてのマッピングには、それが存在する理由が文書化されているべきである。

---

### 3-2. ディレクトリ構成

Neovimは`~/.config/nvim/`から設定を読み込む。構成は標準的なLuaモジュールの規約に従っている。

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

各モジュールは`init.lua`から明示的に読み込む。

```lua
require("core.options")
require("core.keymaps")
require("core.autocmds")
require("plugins")
```

---

### 3-3. コア設定（`init.lua`）

#### エディタオプション（`lua/core/options.lua`）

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

#### 自動コマンド（`lua/core/autocmds.lua`）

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

### 3-4. プラグイン管理

#### プラグインマネージャー：`lazy.nvim`

`lazy.nvim`はイベント、ファイルタイプ、コマンドによる遅延読み込みに対応しており、起動時間を大幅に短縮できる。

**ブートストラップ用スニペット**（`init.lua`の冒頭）：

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

#### プラグイン一覧

| 分類 | プラグイン | 用途 |
| --------------- | --------------------------------- | --------------------------------------- |
| パッケージマネージャー | `folke/lazy.nvim` | 遅延読み込みに対応したプラグイン管理 |
| LSP | `neovim/nvim-lspconfig` | Language Server Protocolクライアントの設定 |
| LSPインストーラー | `williamboman/mason.nvim` | LSPサーバー、リンター、フォーマッターの管理 |
| 補完 | `hrsh7th/nvim-cmp` | 自動補完エンジン |
| スニペット | `L3MON4D3/LuaSnip` | スニペットエンジン |
| 構文 | `nvim-treesitter/nvim-treesitter` | ASTベースのシンタックスハイライト |
| ファインダー | `nvim-telescope/telescope.nvim` | ファイル、バッファ、LSPを横断するファジーファインダー |
| ファイルツリー | `nvim-tree/nvim-tree.lua` | サイドバー型のファイルエクスプローラー |
| Git | `lewis6991/gitsigns.nvim` | インラインでのgit blameとハンク間の移動 |
| ステータスライン | `nvim-lualine/lualine.nvim` | 設定可能なステータスライン |
| テーマ | `folke/tokyonight.nvim` | カラースキーム |
| コメント | `numToStr/Comment.nvim` | スマートなコメントの切り替え（`gcc`、`gc`） |
| 自動ペア | `windwp/nvim-autopairs` | 括弧や引用符を自動的に閉じる |

---

### 3-5. キーマッピング

- **リーダーキー**：`<Space>`
- マッピングは`lua/core/keymaps.lua`で定義する
- すべてのマッピングでは、デフォルトで`{ noremap = true, silent = true }`を使用する

```lua
local map = vim.keymap.set
vim.g.mapleader = " "
```

#### ナビゲーション

| モード | マッピング | 動作 |
| ------ | --------------------------- | -------------------------------- |
| ノーマル | `<leader>e` | ファイルエクスプローラーの表示切り替え（nvim-tree） |
| ノーマル | `<C-h/j/k/l>` | 分割ウィンドウ間の移動 |
| ノーマル | `<leader>bn` / `<leader>bp` | 次/前のバッファ |
| ノーマル | `<leader>bd` | 現在のバッファを削除する（閉じる） |

#### 検索（Telescope）

| モード | マッピング | 動作 |
| ------ | ------------ | ----------------------------- |
| ノーマル | `<leader>ff` | ファイルを検索する |
| ノーマル | `<leader>fg` | ライブgrep（内容を検索する） |
| ノーマル | `<leader>fb` | 開いているバッファを閲覧する |
| ノーマル | `<leader>fh` | ヘルプタグを検索する |

#### LSP

| モード | マッピング | 動作 |
| ------ | ------------ | ---------------------------------- |
| ノーマル | `gd` | 定義へ移動する |
| ノーマル | `gr` | 参照を表示する |
| ノーマル | `K` | ドキュメントをホバー表示する |
| ノーマル | `<leader>rn` | シンボル名を変更する |
| ノーマル | `<leader>ca` | コードアクション |
| ノーマル | `[d` / `]d` | 前/次の診断へ移動する |

#### Git

| モード | マッピング | 動作 |
| ------ | ------------ | -------------------- |
| ノーマル | `<leader>gh` | ハンクをプレビューする |
| ノーマル | `<leader>gb` | インラインblameの切り替え |
| ノーマル | `]h` / `[h` | 次/前のハンク |

---

### 3-6. LSPと自動補完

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

#### On-Attach関数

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

#### 補完ソース（nvim-cmp）

```lua
sources = cmp.config.sources({
  { name = "nvim_lsp" },   -- LSP completions
  { name = "luasnip" },    -- Snippet completions
  { name = "buffer" },     -- Words from current buffer
  { name = "path" },       -- Filesystem paths
})
```

---

### 3-7. ファイルナビゲーションと検索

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

### 3-8. UIと外観

#### カラースキーム

```lua
require("tokyonight").setup({
  style = "storm",
  transparent = false,
  terminal_colors = true,
})
vim.cmd("colorscheme tokyonight")
```

#### ステータスライン（lualine）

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

### 3-9. ワークフローのパターン

#### プロジェクトを開く

1. ターミナルでプロジェクトのルートに移動する
2. `nvim .`を実行する。nvim-treeが自動的に開く
3. `<leader>ff`でエントリファイルをファジー検索する
4. バッファを開くと、LSPが自動的にアタッチされる

#### コードナビゲーションの流れ

```
gd           →  definition
K            →  hover docs
gr           →  references (in Telescope)
<leader>rn   →  rename across project
```

#### Gitワークフロー

- `<leader>gb`で行ごとのインラインblameを切り替える
- `]h` / `[h`で変更されたハンクを順に移動する
- `:Git`（fugitive）を実行するか、ターミナルの分割ウィンドウで`git commit`を実行する

---

### 3-10. トラブルシューティング

| 症状 | 考えられる原因 | 対処法 |
| -------------------- | ---------------------------- | ---------------------------------------- |
| LSPがアタッチされない | サーバーが未インストール | `:Mason`を実行してサーバーをインストールする |
| 補完が表示されない | `nvim-cmp`のソースが不足している | `cmp.lua`の`sources`を確認する |
| 起動が遅い | `VimEnter`で重いプラグインを読み込んでいる | `event = "BufReadPost"`を追加して遅延読み込みにする |
| Treesitterのエラー | パーサーが未インストール | `:TSInstall <lang>`を実行する |
| キーマッピングの競合 | `<leader>`のバインドが重複している | `:verbose map <leader>x`で検索する |

---

## 4 init.lua 逐行解説

### 1行目：リーダーキー

```lua
vim.g.mapleader = " "
```

リーダーキーをスペースに設定する。リーダーキーは、独自のキーマッピングのプレフィックスとして使用される。

### 2行目：テーマの色の変数

```lua
local bg_color = os.getenv("COLOR_BG_LIGHTER") or "#444444"
```

環境変数`COLOR_BG_LIGHTER`から背景色を取得する。設定されていない場合は`#444444`（ダークグレー）を既定値とする。

### 3-7行目：エディタの基本設定

```lua
vim.cmd("syntax on")
vim.o.clipboard = "unnamedplus"
vim.o.number = true
vim.o.relativenumber = true
vim.o.termguicolors = true
```

- 3行目：すべてのファイルタイプでシンタックスハイライトを有効にする
- 4行目：ヤンク/ペースト操作にシステムのクリップボードを使用する
- 5行目：絶対行番号を表示する
- 6行目：相対行番号（現在行からの距離）を表示する
- 7行目：ターミナルで24ビットRGBカラーへの対応を有効にする

### 8-10行目：インデントの設定

```lua
vim.opt.tabstop = 2
vim.opt.shiftwidth = 2
vim.opt.expandtab = true
```

- 8行目：タブ文字をスペース2つ分の幅で表示する
- 9行目：インデント操作でスペース2つを使用する
- 10行目：タブをスペースに変換する

### 11行目：背景色

```lua
vim.api.nvim_set_hl(0, "Normal", { bg = bg_color })
```

通常テキストの背景色を、2行目で取得した値に設定する。

### 12-13行目：Markdownプレビューの設定

```lua
vim.g.mkdp_auto_close = 1
vim.g.mkdp_browser = "chromium"
```

- 12行目：バッファを閉じると、Markdownプレビューも自動的に閉じる
- 13行目：Markdownプレビュー用のブラウザとしてChromiumを設定する

### 14-18行目：NERDTreeの自動起動

```lua
vim.api.nvim_create_autocmd("VimEnter", {
  callback = function()
    vim.cmd("NERDTree")
  end,
})
```

Vimの起動時に、NERDTreeファイルエクスプローラーを自動的に開く。

### 19-27行目：NERDTreeのみが残った場合の自動終了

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

- 21行目：リストされているすべてのバッファの一覧を取得する
- 22行目：タブの総数を取得する
- 23-24行目：単一のタブにNERDTreeのバッファしか残っていない場合、Vimを終了する

### 28-35行目：メインウィンドウへの自動フォーカス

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

- 29行目：NERDTreeのバッファが開かれたときに発火する
- 31-33行目：10msの遅延の後、カーソルを右側のウィンドウ（メインエディタ）に移動する

### 36-52行目：NERDTreeのウィンドウのみが残った場合にVimを閉じる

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

- 38行目：すべてのウィンドウIDを取得する
- 39行目：NERDTreeのウィンドウのみが存在すると仮定する
- 40-47行目：各ウィンドウを確認し、NERDTree以外のウィンドウが見つかった場合はフラグをfalseにする
- 48-50行目：NERDTreeのウィンドウのみが残っている場合、Vimを終了する

### 53-54行目：Home/Endキーのマッピング

```lua
vim.keymap.set({ "n", "i", "v" }, "<C-a>", "<Home>", { noremap = true, silent = true, desc = "BOL" })
vim.keymap.set({ "n", "i", "v" }, "<C-e>", "<End>",  { noremap = true, silent = true, desc = "EOL" })
```

- 53行目：Ctrl+Aに行頭への移動を割り当てる（ノーマル、インサート、ビジュアルの各モード）
- 54行目：Ctrl+Eに行末への移動を割り当てる

### 55-56行目：Telescopeのキーマッピング

```lua
vim.keymap.set("n", "<C-p>", ":Telescope find_files<CR>", { noremap = true, silent = true })
vim.keymap.set("n", "<C-f>", ":Telescope live_grep<CR>", { noremap = true, silent = true })
```

- 55行目：Ctrl+Pでファジーファイルファインダーを開く
- 56行目：Ctrl+Fでライブgrep検索を開く

### 57行目：インサートモードの終了

```lua
vim.keymap.set("i", "<M-g>", "<Esc>", { noremap = true, silent = true, desc = "Exit insert mode" })
```

Alt+Gにインサートモードの終了を割り当てる（Escの代替）。

### 58-76行目：ターミナルの表示切り替え機能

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

- 58行目：Super+\にターミナルの表示切り替えを割り当てる
- 59-72行目：既存のターミナルバッファがあるかを確認する
- 62-64行目：ターミナルが表示されている場合は閉じる
- 66-70行目：ターミナルが存在するが非表示の場合は、下部の15行の分割ウィンドウに表示する
- 73-75行目：ターミナルが存在しない場合は、下部の分割ウィンドウに新たに作成する

### 77行目：ターミナルモードの終了

```lua
vim.keymap.set("t", "<Esc>", [[<C-\><C-n>]], { noremap = true, silent = true })
```

Escに、ターミナルモードを終了してノーマルモードに戻る操作を割り当てる。

### 78-81行目：ウィンドウ間の移動（ノーマルモード）

```lua
vim.keymap.set("n", "<D-h>", "<C-w>h", { noremap = true, silent = true })
vim.keymap.set("n", "<D-j>", "<C-w>j", { noremap = true, silent = true })
vim.keymap.set("n", "<D-k>", "<C-w>k", { noremap = true, silent = true })
vim.keymap.set("n", "<D-l>", "<C-w>l", { noremap = true, silent = true })
```

ノーマルモードで、Super+h/j/k/lにウィンドウ間の移動（左/下/上/右）を割り当てる。

### 82-85行目：ウィンドウ間の移動（ターミナルモード）

```lua
vim.keymap.set("t", "<D-h>", [[<C-\><C-n><C-w>h]], { noremap = true, silent = true })
vim.keymap.set("t", "<D-j>", [[<C-\><C-n><C-w>j]], { noremap = true, silent = true })
vim.keymap.set("t", "<D-k>", [[<C-\><C-n><C-w>k]], { noremap = true, silent = true })
vim.keymap.set("t", "<D-l>", [[<C-\><C-n><C-w>l]], { noremap = true, silent = true })
```

ターミナルモードからの同様のウィンドウ間の移動（まずターミナルモードを終了してから移動する）。

### 86-95行目：Lazy.nvimのブートストラップ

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

- 86行目：lazy.nvimのインストール先のパスを設定する
- 87-94行目：lazy.nvimがインストールされていない場合、GitHubからクローンする
- 95行目：lazy.nvimをランタイムパスに追加する

### 96-224行目：プラグインの設定

#### 97-98行目：基本プラグイン

```lua
{ "tpope/vim-fugitive" },
{ "preservim/nerdtree" },
```

- 97行目：Gitとの連携のためにvim-fugitiveをインストールする
- 98行目：NERDTreeファイルエクスプローラーをインストールする

#### 99-105行目：Telescopeファジーファインダー

```lua
{ "nvim-lua/plenary.nvim" },
{
  "nvim-telescope/telescope.nvim",
  tag = "0.1.8",
  dependencies = { "nvim-lua/plenary.nvim" },
  cmd = "Telescope",
},
```

- 99行目：plenary.nvim（必須の依存関係）をインストールする
- 100-105行目：Telescope v0.1.8をインストールし、Telescopeコマンドが使用されたときにのみ読み込む

#### 106-110行目：Markdownプレビュープラグイン

```lua
{
  "iamcco/markdown-preview.nvim",
  ft = { "markdown" },
  build = "cd app && npm install",
},
```

- 107行目：markdown-previewプラグインをインストールする
- 108行目：Markdownファイルでのみ読み込む
- 109行目：インストール後にnpm installを実行する

#### 111-120行目：Treesitter構文パーサー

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

- 112行目：高度なシンタックスハイライトのためにTreesitterをインストールする
- 113行目：インストール後に:TSUpdateを実行する
- 114行目：ファイルの読み込み時/作成時に読み込む
- 115-119行目：ハイライトを有効にするよう設定する

#### 121-139行目：LSPの設定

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

- 121行目：基本となるLSP設定プラグインをインストールする
- 122-128行目：LSPサーバーを管理するためのMasonをインストールする
- 129-139行目：Masonとlspconfigを橋渡しするプラグインをインストールし、lua_lsが利用可能であれば設定する

#### 140-192行目：補完プラグイン群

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

- 141行目：自動補完エンジンnvim-cmpをインストールする
- 142行目：インサートモードに入ったときに読み込む
- 143-149行目：補完ソースの依存関係を宣言する
- 154-158行目：LuaSnipによるスニペット展開を設定する
- 159-180行目：キーマッピング（Ctrl+Spaceで手動で起動、Enterで確定、Tab/Shift+Tabで項目間を移動）
- 181-185行目：補完ソース（LSP、スニペット、ファイルパス）
- 187-190行目：コマンドライン補完の設定

#### 193-219行目：AIアシスタントプラグイン（無効化）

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

- 194行目：AvanteのAIアシスタントプラグインをインストールする
- 195行目：現在は無効化されている
- 198行目：インストール後にmakeコマンドを実行する
- 199-205行目：依存関係を宣言する
- 206-218行目：Claudeプロバイダーを用いた設定。モデルは環境変数から取得し、自動提案は無効にする

#### 220-224行目：Lazy.nvimのオプション

```lua
}, {
  lockfile = vim.fn.stdpath("config") .. "/lazy-lock.json",
  checker = { enabled = true, notify = false },
  change_detection = { notify = false },
})
```

- 221行目：プラグインのバージョンを再現可能にするため、ロックファイルの場所を設定する
- 222行目：更新チェッカーを有効にするが、通知は無効にする
- 223行目：変更検知の通知を無効にする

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
|Ctrl+R|現在のファイルに別のファイルを挿入する|
|Ctrl+X|nanoを出る|'**Ex**it'の略|

### テキストの編集
|ショートカット|機能|由来・覚え方|
|---|---|---|
|Ctrl+K|現在の行をカットバッファに切り取る
|Alt+6|現在の行をカットバッファにコピーする
|`Ctrl`+`U`|カットバッファの内容を貼り付ける

|Ctrl+]|現在の単語を補完する|
|Alt+3|行/範囲をコメントアウト/コメント解除する|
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
|Alt+B|後ろ方向に次の一致箇所を検索する
|Alt+F|前方向に次の一致箇所を検索する|
|Alt+R|置換を開始する|

### 削除
Ctrl+H	カーソルの前の文字を削除する      
Ctrl+D	カーソル位置の文字を削除する
Alt+Bsp	左側の単語を削除する
Ctrl+Del   	右側の単語を削除する
Alt+Del	現在の行を削除する

操作
Ctrl+T   	コマンドを実行する
Ctrl+T Ctrl+S	スペルチェックを実行する
Ctrl+T Ctrl+Y	構文チェックを実行する
Ctrl+T Ctrl+O  	フォーマッターを実行する
Tab	マークした範囲をインデントする
Shift+Tab   	マークした範囲のインデントを解除する
Ctrl+J	段落または範囲を整形する
Alt+J	バッファ全体を整形する
Alt+:	マクロの記録を開始/停止する      
Alt+;	マクロを再生する

### カーソル移動
|ショートカット|機能|由来・覚え方|
|---|---|---|
|<-|1文字戻る
|->|1文字進む
|Ctrl+Left|1単語戻る
|Ctrl+Right|1単語進む
|Ctrl+A|行頭へ
|Ctrl+E|行末へ

|Ctrl+P|1行上へ
|Ctrl+N|1行下へ

|Ctrl+Up|前のブロックへ
|Ctrl+Down|次のブロックへ

|Ctrl+Y|1ページ上へ
|Ctrl+V|1ページ下へ

|Alt+\ |バッファの先頭へ|
|Alt+/|バッファの末尾へ

特殊な移動
Alt+G    	指定した行へ移動する
Alt+]	対応する括弧へ移動する
Alt+Up	表示領域を上にスクロールする
Alt+Down	表示領域を下にスクロールする
Alt+<	前のバッファに切り替える
Alt+>	次のバッファに切り替える

情報
Ctrl+C   	カーソル位置を表示する
Alt+D	行/単語/文字の数を表示する
Ctrl+G	ヘルプテキストを表示する

その他
Alt+A	マークのオン/オフ
Alt+T     	バッファの末尾まで切り取る
Alt+V	次のキー入力をそのまま入力する
Alt+C	位置情報の常時表示のオン/オフ
Alt+N	行番号の表示のオン/オフ
Alt+P	空白文字の可視化のオン/オフ
Alt+S	ソフトラップのオン/オフ
Alt+X	ヘルプ行の表示/非表示
Alt+Z	情報バーの表示/非表示
Ctrl+L	画面を再描画する

# 参考文献
https://www.nano-editor.org/


# エディタとページャ


## エディタ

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

- 基本正規表現
    
    通常の正規表現の基本的な機能を提供します。文字や文字クラス、繰り返し、アンカー（先頭や末尾を指定するための特殊な文字）などのパターンマッチングをサポートします。
    
    **.     ^ $     * + ?     |     (   )[   ]**
    
    ****これらの特殊文字を正規表現では、**「メタ文字」**と呼んでいます。
    
    - .（ドット）
        
        **なんでもいい１文字**
        を表現することができます。
        
        - 例
            
            "c.t"
            
            "cat"、"cut"、"cot"など
            
            "c\nat"には一致しない。
            
    - ^（キャレット）
        
        行の先頭
        
        - 例
            
            ```jsx
            ^Hello
            ```
            
            ```jsx
            Hello, world!
            ```
            
            には一致するが、次には一致しない。
            
            ```jsx
            Hi, Hello
            ```
            
    - $（ドル記号）
        
        行の終わり
        
        "world!$" 
        
        "Hello, world!"には一致するが、"Hello, world! Hi"には一致しない。
        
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
        
        この正規表現って英語専用？笑
        
    
    - |
        
        | で区切られた文字列のいずれかの文字列が存在した時に、正規表現に合致したことになります。
        
    - [  ]
        
        [ ] で括られた中の文字は、その中のどれか１つに合致
        
        [ ] の中で \ の文字を指定した場合は、 \\ と記述しないと誤検索
        
    - (  )
        
        (じゃ)+ーん
        
        >検索できる文字列の例　じゃーん   じゃじゃーん   じゃじゃじゃーん
        
        この例では、( ) が使用されていますが、 + の直前の文字というのは、従来の１文字ではなく、( )に囲まれた部分の文字列になります。
        
        つまり、「じゃ」の１回以上の繰り返しということになる訳です。
        
- 拡張正規表現
    
    基本的な正規表現に加えて、さらに高度な機能を提供します。特に、グループ化、バックリファレンス（前にマッチした部分を後で参照するための仕組み）、複数のオプションの中からマッチさせる機能などが追加されています
    
- Perl互換正規表現; PCRE
    
    Perlの正規表現を拡張し、他のプログラミング言語やツールでも利用できるようにしたものです。PCREは非常に強力な機能を提供し、バックリファレンスや後方参照など、多くの高度なパターンマッチング機能をサポートしています。
    
- POSIX正規表現
    
    POSIX（Portable Operating System Interface）規格に基づいて定義された正規表現です。主にUnix系のシステムで使用されます。基本的な正規表現に近い機能を提供しますが、POSIX拡張正規表現としてより強力な機能も存在します。

# 正規表現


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
