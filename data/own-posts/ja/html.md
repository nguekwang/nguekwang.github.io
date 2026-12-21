---
title: CLAUDE
genre: web
---

```html
<div class="div1">This is div1</div>
<div class="div2">This is div2</div>
<div class="div3">This is div3</div>
```

長方形。

縦に並ぶ。

`display:`

### How we make use of `class=`

1. Define the 
2. Style pulpable contents uniformedly with scc

Asign class to every tag which is shown on the production env because they are all styled with css or sass.

`<head></head>`<->`<body></body>`

検索エンジン・ブラウザに向けた情報<->ユーザに向けた情報

かくす部分<->見せる部分

- how to define attribute
    
    ```html
    <name_of_tag name_of_attribut="value_of_attribute">
    </name_of_tag>
    ```
    

### `<head></head>`

<title></title>

Webサイト・Webページのタイトルを指定する

<meta></meta>

descriptionやcanonicalなどSEO的な目的で使用される

<link></link>

CSSファイルやアイコンフォントなど外部にあるファイルを読み込む

<script></script>

Javascriptファイルを読み込む

# `<body></body>`

大前提、長方形である。

- `<nav></nav>`
    
    defines a set of navigation links
    
    ```html
    <nav>
      <a href="/html/">HTML</a>
      <a href="/css/">CSS</a>
      <a href="/js/">JavaScript</a>
      <a href="/python/">Python</a>
    </nav>
    ```
    
- `<label></label>`
    
    `<label>`タグは、`<input>`や`<textarea>`などの入力欄に対してキャプション（説明）をつけるために使います。おもに「何を入力する欄なのか」が分かるように、テキストや画像を入れます。
    
    - `<label for="...">`
        
        id=”…”を含む
        
    
    <aside>
    `<div>`、`<span>`、`<img>`など、さまざまな要素を入れることができます。`<label>`に囲まれた部分がクリック可能領域になります。
    
    </aside>
    
    - <input type=”…” name=”…” id=”…”></input>
        - `type`
            
            送信するファイルを選択する。
            
            - type属性が指定されていない場合は、テキストとして扱われる。
            - `type="file"`->`accept="..."`
                - `accept="audio/*"`
                    
                    audio file
                    
                    - `accept="video/*"`
                        
                        video file
                        
                - `accept="image/*"`
                    
                    image file
                    
                
                | **ファイル拡張子** | **.jpgや.pdfといった拡張子で取り扱うファイル** |
                | --- | --- |
                | **MIMEタイプ** | **有効なMIMEタイプで拡張子のないものtext/plain等** |
            - `type="text"`
                
                7行のテキスト入力欄
                
            - `type="number"`
                
                rangeは厳密ではない大まかな数字
                
            - `type="range"`
                
                numberは厳密な半角数字
                
            - `type="tel"`
            - `type="email"`
                
                自動的に@が含まれているか判定してくれる
                
            - `type="url"`
                
                http(s)://から始まる文字列以外は「URLを入力してください」とエラーが出る。 
                
            - `type="password"`
                
                入力した値を、・で表す事ができる。
                
                また、type属性をこれにした場合、
                
                `maxlength=""`
                
            - `type="color"`
            - `type="checkbox"`
            - `type="radio"`
            - `type=”search”`
            - `type=”hidden”`
            - `type=”reset”`
            - `type=”button”`
            - `type=”submit”`
            
            **time**
            
            - `type="date"`
            - `type="month"`
            - `type="week"`
            - `type="time"`
            - `type="datetime-local"`
        - `name`
        - `id="..."`
            
            <label for=”…”></label>と組み合わせるために使う
            
    - <button></button> or <input type="button">
        
        <button></button> can include daughter element while <input type=”input”> cannot.
        
    - `<label>`の中に入れては行けないもの
        - `<a>` and `<button>`
            
            ページの遷移や画面の変化を伴うため、ラベルをクリックしたときに入力欄をアクティブにするのが難しくなるためです。
            
        - `<h1>`〜`<h6>`
            
            これはアクセシビリティ上の理由です。一部の読み上げソフトでは、見出しタグ内のテキストを「セクション（文章のまとまり）のタイトル」として認識します。「入力欄の説明」の役割をする`<label>`と、「セクションのタイトル」の役割をする見出しタグが混在すると、その部分の役割が正しく認識されない。
            
        - `<label>`
            
            <label></label>は入れ子にできない。
            
- `<div></div>`
    
    easily styled by using the `class` or `id`
    
    a division or a section in an HTML document.
    
    <aside>
     By default, browsers always place a line break before and after the `<div>` element.
    
    </aside>

---

ではいよいよ、Webページを作っていきます。
4章で学習する内容を概観します。
1. まず、HTMLのテンプレートを紹介し、その中身を分解・分析します。これは、全てのWebサイトやWebアプリに共通のテンプレートです。
2. 次に、HTMLのテンプレートが大きく分けて二つの部分からできていることを紹介します。ちなみに、その2つの部分というのは**ヘッド**部分と**ボディ**部分です。それらについて軽く説明すると、以下のようになります。

||内容|
|---|---|
|ヘッド|Webページ自体の基本設定を記述します。|
|ボディ|実際のページの内容を作っていきます|

```text
!
!!!

Emmet Abbreviation

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    |
</body>
</html>
```

3. `<head>`と`</head>`の間に入る要素を全て最大限分かりやすくして徹底解説します。
4. `<body>`と`</body>`の中に入る要素は`<head></head>`に比べて非常に多いです。そのため、 wi
    a. 

# ドキュメントの全体像
```html:index.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    
</body>
</html>
```
```text
<html>
├── <head>
│   ├── <title>
│   ├── <style>
│   ├── <base>
│   ├── <link>
│   └── <meta>
└── <body>
    ├── <header>
    ├── <main>
    └── <footer>
```

# `<html></html>`
これは「ルート要素」と呼ばれ、
このタグに挟まれたものが全てHTMLで書かれたものであるということを表します。この外側には何も書きません。
**Advanced**
ページ全体の設定
```html:index.html
<head>
    <base>
</head>
```
# `<head>`と`</head>`の間
# `<body>`と`</body>`の間
`<head></head>`と`<body></body>`の二つです。

---

---
layout: '@layout/Layout.astro'
---
# HTML
```html:index.html
<dialog>
    <p></p>
    <form>
    </form>
</dialog>
```

---

---
layout: '@layout/Layout.astro'
---
```html:index.html
<details>
    <summary>
    </summary>
</details>
```
