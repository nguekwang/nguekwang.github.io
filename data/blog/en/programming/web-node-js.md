---
title: CLAUDE
genre: programming
---

JavaScriptをローカルで実行するためのソフトウェア。これによってブラウザだけでなくスマホアプリやデスクトップアプリでもJavaScriptを実行できるようになった。

**Node.js**のJavaScriptでは、ECMAScriptに加えてCommonJSというモジュールを使うことができる。

```mermaid
graph TD
    A[JavaScript Engine] --> B[ECMAScript]
    A --> C[CommonJS]
    style A stroke:#333,stroke-width:2px
    style B stroke:#333
    style C stroke:#333
```

Vue.jsやReact.jsのようなフレームワークはNode.jsとは根本的に違うものなので混同しないように。

```mermaid
graph TD
    subgraph Browser
        A[ECMAScript]
        B[Web API]
    end
    
    subgraph Node.js
        C[ECMAScript]
        D[CommonJS]
    end

    E[Code that works across different environments is called Universal JavaScript]
    
    A -- Runs in --> E
    C -- Runs in --> E

    style A stroke:#333
    style B stroke:#333
    style C stroke:#333
    style D stroke:#333
    style E stroke:#333,stroke-width:2px

```

ブラウザからJavaScriptを実行する能力のみを抽出

---

# Install Node.js

### Install

```
brew install node@20
```

### Check the version of Node.js

```
node -v
```

### Check the version of npm

```
npm -v
```

---

# Execute the .js file on Terminal

### Execute`.js` file

```
node main.js
```

### Execute the code on Terminal

Write ECMAScript script after this option.

```
node -e[--eval=...]
```

---

 ポップアップが出る条件
Chrome で「インストール可能」と認識されるには、大体こんな条件を満たす必要がある：

1. サイトが HTTPS で提供されていること
セキュリティが前提。HTTP では出ない。
2. manifest.json をルートに置いて、以下の情報が定義されていること：
name または short_name
icons（192x192 以上、512x512 以上が推奨）
start_url
display（standalone や fullscreen が多い）
background_color と theme_color
3. 

    
    ```json
    
    ```
    
4. Service Worker が登録されていること
オフライン対応やキャッシュ戦略を提供するためのスクリプト。
最低限「fetch イベントをキャッチして何か返す」必要がある。
5. ユーザーがそのサイトをある程度「利用した」後
いきなり初回では出ない。
Chrome 側で「ユーザーがある程度興味を持っている」と判断したときに、バナーや「+ インストール」ボタンを出してくれる。

---
 実際に出る場所
スマホ Chrome-> 画面下に「ホーム画面に追加」みたいなポップアップが出る。
PC Chrome-> アドレスバー右端に「インストール」アイコン（パソコンに矢印）が表示される。

---
 自作アプリに出させるには
1. サイトを HTTPS で公開する（例: GitHub Pages, Vercel, Netlify）。

2. manifest.json を作って `<link rel="manifest" href="/manifest.json">` を `<head>` に追加。

3. Service Worker を navigator.serviceWorker.register('/sw.js') で登録。

4. ある程度使ってもらうと、Chrome が自動的にポップアップを出す。

---
 補足：もし「自分で好きなタイミングで出したい」なら、beforeinstallprompt イベントを使って、ユーザーにカスタムボタンを押させる形で インストールプロンプトを手動で発火 させることもできるよ。
