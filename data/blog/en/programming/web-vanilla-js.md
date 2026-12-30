---
title: Vanilla.js
genre: programming
---

Vanilla.jsとは、フレームワークを用いず、素のHTML、CSS、JavaScriptのみでフロントエンドを構築することを指す。フレームワークは、素のブラウザプラットフォームに対して何ら機能を追加するものではない。フレームワークが描画またはスケジューリングするものはすべて、素のJavaScriptが直接呼び出すものと同じDOM APIおよびWeb APIに帰着する。フレームワークが加えるのは使い勝手であり、それはより上位の、変化の速い層である。プラットフォームを直接の対象として構築すれば、フレームワークのメジャーバージョンで互換性が失われた際にもコードが陳腐化しない。本ナレッジベースも、自らのサイトをこの方法で構築している。

以下の例では、単一ファイルコンポーネントに対するプラットフォームネイティブの解であるWeb Componentsを用いて、再利用可能なコンポーネントを構築する。

## HTMLでSFCを作って、インポートする方法

```jsx
export class MyComponent extends HTMLElement {
  constructor() {
    super();
    const template = document.getElementById("my-component");
    const shadow = this.attachShadow({ mode: "open" });
    shadow.appendChild(template.content.cloneNode(true));
  }
  
  connectedCallback() {
    this.shadowRoot.querySelector("button")
      .addEventListener("click", () => alert("Clicked!"));
  }
}
```

```jsx
customElements.define("my-component", MyComponent);
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SFC in Vanilla.js</title>
</head>
<body>
  <!-- コンポーネントの呼び出し -->
  <my-component></my-component>

  <!-- template 読み込み -->
  <script src="MyComponent.html" type="text/html"></script>

  <!-- JS モジュール読み込み -->
  <script type="module" src="./MyComponent.js"></script>
</body>
</html>
```

自分でHTML要素を作る
Vanilla JS（`<script type="module">`または`<script>`を使用する場合）では、HTML内におけるカスタム要素に対する`<script>`の配置順序が重要となる。
