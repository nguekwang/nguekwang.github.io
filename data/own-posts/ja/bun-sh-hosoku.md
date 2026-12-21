---
title: 金輪際npm, npxを使ってはいけない。bun, bunxを使おう の補足
genre: dev-tools
---

[金輪際npm, npxを使ってはいけない。bun, bunxを使おう](../bun-sh/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。

## フレームワークのインストールの続き

元の記事は `bun create [フレームワーク名]` の行で止まっている。Bun の説明書きでは、`bun create <template>` は `bunx create-<template>` と同じ意味になる。つまり、各フレームワークが npm に出している `create-<名前>` というパッケージを取ってきて実行する。

```sh
# 例: Vite で始める (create-vite を実行する)
bun create vite my-app

# 例: Astro で始める (create-astro を実行する)
bun create astro my-app
```

ただし `react` と `next` の2つは、`create-react` や `create-next` を実行せず、案内を表示するだけである。Next.js で始めるときは、次のように Next.js 自身の作成コマンドを使う。

```sh
bunx create-next-app my-app
```

作ったあとの流れは次のとおりである。

```sh
cd my-app
bun install
bun run dev
```

## npm と npx との対応

| npm と npx | bun と bunx |
| --- | --- |
| `npm install` | `bun install` |
| `npm install <パッケージ>` | `bun add <パッケージ>` |
| `npm install -D <パッケージ>` | `bun add -d <パッケージ>` |
| `npm uninstall <パッケージ>` | `bun remove <パッケージ>` |
| `npm run <スクリプト>` | `bun run <スクリプト>` |
| `npx <コマンド>` | `bunx <コマンド>` |

## 出典

- [Bun の説明書き: bun create](https://bun.sh/docs/cli/bun-create)
- [Bun の説明書き: bun install](https://bun.sh/docs/cli/install)
- [Bun の説明書き: bunx](https://bun.sh/docs/cli/bunx)
