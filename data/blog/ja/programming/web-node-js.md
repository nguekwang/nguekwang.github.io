---
title: CLAUDE
---

JavaScriptをローカルで実行するためのソフトウェアである。これによって、ブラウザだけでなくスマートフォンアプリやデスクトップアプリでもJavaScriptを実行できるようになった。

**Node.js**のJavaScriptでは、ECMAScriptに加えてCommonJSというモジュールを使用できる。

```mermaid
graph TD
    A[JavaScript Engine] --> B[ECMAScript]
    A --> C[CommonJS]
    style A stroke:#333,stroke-width:2px
    style B stroke:#333
    style C stroke:#333
```

Vue.jsやReact.jsのようなフレームワークはNode.jsとは根本的に異なるものであるため、混同しないよう注意されたい。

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

# Node.jsのインストール

### インストール

```
brew install node@20
```

### Node.jsのバージョンの確認

```
node -v
```

### npmのバージョンの確認

```
npm -v
```

---

# ターミナルでの.jsファイルの実行

### `.js`ファイルの実行

```
node main.js
```

### ターミナルでのコードの実行

このオプションの後にECMAScriptのスクリプトを記述する。

```
node -e[--eval=...]
```

---

 ポップアップが表示される条件
Chromeで「インストール可能」と認識されるには、おおむね次の条件を満たす必要がある。

1. サイトがHTTPSで提供されていること
セキュリティが前提である。HTTPでは表示されない。
2. manifest.jsonをルートに配置し、以下の情報が定義されていること。
nameまたはshort_name
icons（192x192以上、512x512以上を推奨）
start_url
display（standaloneやfullscreenが多い）
background_colorとtheme_color
3. 

    
    ```json
    
    ```
    
4. Service Workerが登録されていること
オフライン対応やキャッシュ戦略を提供するためのスクリプトである。
最低限、「fetchイベントを捕捉して何らかの応答を返す」必要がある。
5. ユーザーがそのサイトをある程度「利用した」後であること
初回訪問時にいきなり表示されることはない。
Chrome側で「ユーザーがある程度関心を持っている」と判断した場合に、バナーや「+ インストール」ボタンが表示される。

---
 実際に表示される場所
スマートフォン版Chrome-> 画面下部に「ホーム画面に追加」のようなポップアップが表示される。
PC版Chrome-> アドレスバーの右端に「インストール」アイコン（パソコンに矢印）が表示される。

---
 自作アプリで表示させるには
1. サイトをHTTPSで公開する（例：GitHub Pages、Vercel、Netlify）。

2. manifest.jsonを作成し、`<link rel="manifest" href="/manifest.json">`を`<head>`に追加する。

3. Service Workerをnavigator.serviceWorker.register('/sw.js')で登録する。

4. ユーザーにある程度利用されると、Chromeが自動的にポップアップを表示する。

---
 補足：任意のタイミングで表示させたい場合は、beforeinstallpromptイベントを使用し、ユーザーにカスタムボタンを押させる形でインストールプロンプトを手動で発火させることもできる。
