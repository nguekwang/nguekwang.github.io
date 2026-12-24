---
title: pkg-module
genre: programming
---

関数/クラス単位

# Module system

元々、JavaScriptはbrowserのみで使われる特殊な言語だった。

しかし、Node.jsによって他の言語に昇華する。そこでmodule機能を作るために [CommonJS](https://www.notion.so/CommonJS-11b496eb7c908048a9b7e642c66d7113?pvs=21) が考案された。

1. Node.js
    1. CommonJS

次に、ES6で [ES Modules](https://www.notion.so/ES-Modules-11b496eb7c9080768d65c3039a73a229?pvs=21) が制定される。これはNode.jsでもbrowserでも使われる。

[CommonJS](https://www.notion.so/CommonJS-11b496eb7c908048a9b7e642c66d7113?pvs=21)

[ES Modules](https://www.notion.so/ES-Modules-11b496eb7c9080768d65c3039a73a229?pvs=21)

Do the one action from the following 3 methods.

1. Change the file extension `.js` to `.mjs`
2. Edit `package.json`
    
    ```json
    {
    	"type": "module"
    }
    ```
    
3. Add flag in `node` command in CLI
    
    ```
    node main.js --input-type=module
    ```

## Module system の補足

[Module system](../pkg-module/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。

## CommonJS と ES Modules のリンク先

元の記事の CommonJS と ES Modules のリンクは、削除済みの Notion のページを指していて、今は開けない。中身の要点は次のとおりである。

| | CommonJS | ES Modules |
| --- | --- | --- |
| 生まれ | ブラウザの外で動く JavaScript のために作られ、Node.js が採り入れた | ES6 (ES2015) で言語の仕様として決まった |
| 読み込み | `const x = require("./x")` | `import x from "./x.js"` |
| 書き出し | `module.exports = x` | `export default x` |
| 使える場所 | Node.js | ブラウザと Node.js |
| 読み込みの時点 | 実行中に、`require` の行に来たとき | 実行の前に、全部の `import` を先に解決する |

## ES Modules として動かす3つの方法の補足

元の記事の3つ目の方法 `node main.js --input-type=module` は、ファイルには効かない。Node.js の説明書きでは、`--input-type` は `--eval` で渡した文字列か、標準入力から渡したコードにだけ効く。

```sh
# 効く例: 文字列として渡したコード
node --input-type=module --eval 'import os from "node:os"; console.log(os.arch())'
```

ファイルを ES Modules として動かすときは、1つ目の `.mjs` か、2つ目の `package.json` の `"type": "module"` を使う。

また Node.js 22.7.0 からは、拡張子が `.js` で、近くの `package.json` に `"type"` が無いファイルでも、中に `import` などがあれば ES Modules として動かし直すようになった (module syntax detection)。それでも、毎回の判定の手間を省くため、`"type": "module"` を書いておくのがよい。

## 出典

- [Node.js の説明書き: Command-line API の --input-type](https://nodejs.org/api/cli.html#--input-typetype)
- [Node.js v22.7.0 のリリースノート](https://nodejs.org/en/blog/release/v22.7.0)
