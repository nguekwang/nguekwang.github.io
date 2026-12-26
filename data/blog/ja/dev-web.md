---
title: Web frameworks
genre: web
---

Notes on frameworks and meta-frameworks built on JavaScript. This knowledge base builds its own frontend in Vanilla.js, so these are recorded for reference rather than for use.

| File | Framework |
| --- | --- |
| `overview.md` | The frontend and backend landscape |
| `stack.md` | Assembling a stack |
| `astro.md` | Astro |
| `svelte.md` | Svelte |
| `vue.md` | Vue |

---

---
layout: '@layout/Layout.astro'
---

## Webアプリ開発の用語、本当に分かってる？
フロントエンド・バックエンド、ランタイム、フレームワーク、テスト。この界隈は専門用語で溢れている。しかし、これらの言葉を厳密に理解して使ってるだろうか。
## 理解の鍵はズバリ「スクラッチ開発」にあり
何事も、その歴史を学ぶ（≒時系列で整理する）とよく理解できることが多い。ここではまず、かつてのWeb開である「スクラッチ開発」を紹介する。
スクラッチ開発とは、フレームワークなどは使わずに、HTML, CSS, JavaScriptだけでHP全ての機能を作ることだ。これは、今では最早実際の業務では用いられない開発手法だ。また、スクラッチ開発しか行われていない時代には、AJAXという非同期通信パッケージを用いてサーバとデータのやり取りをしていた。
つまり、スクラッチ開発を行っていた頃は完全にフロントエンドとバックエンドの区別がついていたのだ。
## 
Web開発最先端を行っていたかつてのアメリカのエンジニア界隈では、そもそもフロントエンジニアとバックエンドエンジニアは職業からして異なるものだった。
#### フロントエンジニア
フロントエンジニアは端的に「デザイナー」だった。基本的に情報をコンピュータの画面で見やすく表示するのが本来の目的であったため、JavaScriptを使うとしても基本的にイベントリスナーや簡単なDOM操作に留まった。
#### バックエンドエンジニア
バックエンドエンジニアは端的に「プログラマー」。フロントエンジニアとは対照的に、送られた入力を引数とした関数やデータベース操作のコードをサーバ上で保守管理するのが仕事であった。

これらの対比がはっきりと成立するのも、Webページとサーバの開発手法が根本的に異なったからだ。

## バックエンドもJavaScriptで書くという野心
遂にNext.jsが登場する。フロントエンジニアは、

---

---
layout: '@layout/Layout.astro'
---
# フレームワーク: Svelte、クラウドサービス: Cloudflare
```bash:bash
$ bun create cloudflare@latest . -- --framework=svelte
```
# bunの初期化・インストール
```bash:bash
$ bun init
$ bun install
```
# ルーティング構造の作成
```bash:bash
$ mkdir 1aaa 2bbb 3ccc 4ddd ... Nxxx
$ for i in {1..N}*; do touch $i/+page.svelte; done
```

---

# 前提
## SvelteとSvelteKitの違いは？
SvelteKitは、ReactにおけるNext.jsであり、Vue.jsにおけるNuxtである。
## What is Svelte?
## What is SvelteKit?
# Step initialization
```text
create-svelte version 6.1.2

┌  Welcome to SvelteKit!
│
◇  Where should we create your project?
│    (hit Enter to use current directory)
│
◇  Directory not empty. Continue?
│  Yes
│
◇  Which Svelte app template?
│  SvelteKit demo app
│
◇  Add type checking with TypeScript?
│  Yes, using TypeScript syntax
│
◇  Select additional options (use arrow keys/space bar)
│  Add ESLint for code linting, Add Prettier for code formatting, Add Playwright for browser testing, Add Vitest for unit testing, Try the Svelte 5 preview (unstable!)
│
└  Your project is ready!

✔ Typescript
  Inside Svelte components, use <script lang="ts">

✔ ESLint
  https://github.com/sveltejs/eslint-plugin-svelte

✔ Prettier
  https://prettier.io/docs/en/options.html
  https://github.com/sveltejs/prettier-plugin-svelte#options

✔ Playwright
  https://playwright.dev

✔ Vitest
  https://vitest.dev

Install community-maintained integrations:
  https://github.com/svelte-add/svelte-add

Next steps:
  1: bun install
  2: git init && git add -A && git commit -m "Initial commit" (optional)
  3: bun run dev -- --open

To close the dev server, hit Ctrl-C

Stuck? Visit us at https://svelte.dev/chat
```

---

---
layout: '@layout/Layout.astro'
---
# 1 Astro
## 1.1 プロジェクトを開始する
```shell:Terminal
bun create astro@latest
```
```text
 astro   Launch sequence initiated.

   dir   Where should we create your new project?
         ./second-series

  tmpl   How would you like to start your new project?
         Use blog template

    ts   Do you plan to write TypeScript?
         Yes

   use   How strict should TypeScript be?
         Strict

  deps   Install dependencies?
         Yes

   git   Initialize a new git repository?
         Yes

      ✔  Project initialized!
         ■ Template copied
         ■ TypeScript customized
         ■ Dependencies installed
         ■ Git initialized

  next   Liftoff confirmed. Explore your project!

         Enter your project directory using cd ./second-series
         Run bun run dev to start the dev server. CTRL+C to stop.
         Add frameworks like react or tailwind using astro add.

         Stuck? Join us at https://astro.build/chat

╭─────╮  Houston:
│ ◠ ◡ ◠  Good luck out there, astronaut!
╰─────╯
```
## 1.2 `second-series`ディレクトリに移動する
```shell:Terminal
cd second-series
```
## 1.3 サーバを起動する
```shell:Terminal
bun run dev
```
## 1.4 ブラウザで開く
Astroでは、以下のURLで開くと現段階のサイトの様子を見ることができる。
http://localhost:4321/
```text
Astro Blog                Home   Blog   About

Hello, Astronaut!

Welcome to the official Astro blog starter template. This template serves as a
lightweight, minimally-styled starting point for anyone looking to build a personal
website, blog, or portfolio with Astro.

This template comes with a few integrations already configured in your
astro.config.mjs file. You can customize your setup with Astro Integrations
to add tools like Tailwind, React, or Vue to your project.

Here are a few ideas on how to get started with the template:

  - Edit this page in src/pages/index.astro
  - Edit the site header items in src/components/Header.astro
  - Add your name to the footer in src/components/Footer.astro
  - Check out the included blog posts in src/content/blog/
  - Customize the blog post page layout in src/layouts/BlogPost.astro

Have fun! If you get stuck, remember to read the docs or join us on Discord to
ask questions.
```

# Flask
## .1 インストール
```sh:Terminal
pip3 install flask
pip3 install jinja2
```
## .2 ディレクトリのセットアップ
次に、以下のコマンドをターミナルにコピペする。
```sh:Terminal
mkdir flaskr && mkdir flaskr/templates && touch flaskr/__init__.py flaskr/main.py
```
すると、以下のようなディレクトリ構成ができたはずだ。
```
flaskr
├── __init__.py
├── main.py
└── templates
```
## .3 `init.py`の中身を書く
```python:__init__.py
from flask import Flask
app = Flask(__name__)
```
## .4 `main.py`の中身を書く
```python:main.py
from flaskr import app

@app.route('/')
def index():
    pass
```
