---
title: CSSでHTML要素の位置を変更する手順
genre: web
---

要素の位置を動かすときは、以下の3段階を踏みます。
1. HTML要素を用意する
2. `position`でモードを選択
3. `top`,　`right`,　`bottom`,　`left`で位置を指定する

それぞれ解説します。

## 1 HTML要素を用意する
```html
<div class="box">This is box!</div>
```
何もCSSが適用されていない、裸のHTMLです。

## 2 `position`で配置方法を選択
以下の5つの配置方法があります。**1つのHTML要素につき1つだけ**選べます。
同一の要素に対して複数のモードを指定した場合は、一番最後に指定されたものが適用されます。
```css
.box {
    position: static;
    position: relative;
    position: absolute;
    position: fixed;
    position: sticky;
}
```

|選ぶ値|使い方|注意点|
|---|---|---|
|`static`|本来あるべき場所に留まります。|`top`,　`right`,　`bottom`,　`left`を書いても適用されません。|
|`relative`|本来あるべき場所から移動します。|`top`と`bottom`は、どちらかしか書けません。`right`か`left`は、どちらかしか書けません。|
|`absolute`|親要素かHTML要素を基準に|
|`fixed`|パソコンの画面を基準に決められます。|
|`sticky`|パソコンの画面を基準に決められます。|
モードによって、`top`,　`right`,　`bottom`,　`left`の適用の仕方が変わります。
「HTML要素の場所の決め方」を決める

### ２.1 元々の位置のままなら`static`
**機能**
もしこのように書いた場合、そのHTML要素は、元々あった場所に配置されます。そのため、その後に`top`,　`right`,　`bottom`,　`left`を書いても何も変わりません。当たり前ですね。
ちなみに、HTML要素が重なる順番を指定する`z-index`も`position:static;`では固定され、変更できません。
```css
.box {
    position: static;
}
```
固定されているので、何も変わりません。

### 2.2 微調整には`relative`
下の画像を見てください。これが、`position:relative;`の配置設定のイメージです。
```text
本来の配置場所
┌──────────┐
│          │   bottom: 下へ
│    ┌─────┼────┐
│    │     │    │   right: 右へ
└────┼─────┘    │
     │          │
     └──────────┘
     新しい配置場所
```
また、`top`と`bottom`がどちらも定義された場合は`top`が適用されます。
そして、`left`と`right`がどちらも定義された場合は`left`が適用されます。
例えば、元々の位置から**右に**`50px`, **下に**`100px`ズラしたところにHTML要素を置きたい時を考えましょう。その場合は、
```css
.box {
    position: relative;
    top: 100px;
    rigt: right: 50px;
}
```
あるいは、元々の位置から**左に**`50px`, **下に**`100px`ズラしたところにHTML要素を置きたい時は、
```css
.box {
    position: relative
    top: 100px;
    left: 50px;
}
```
```text
     本来の配置場所
     ┌──────────┐
     │          │   bottom: 下へ
┌────┼─────┐    │
│    │     │    │   left: 左へ
│    └─────┼────┘
│          │
└──────────┘
新しい配置場所
```

### 2.3 子要素を親要素上で配置する`absolute`
Webサイトを開発していると、親要素の中に小要素を並べる時があります。
その時に、小要素は親要素を基準に位置を決める必要があります。そのような時に`absolute`を使います。
その前にまず、配置の基準となる親要素に`relative`を与える必要があります。もし、親要素に`relative`が与えられなかった場合、ユーザのデバイスの画面(ビューポートと言います)を基準に配置されてしまいます。
次に、小要素に`absolute`を与えます。
```css
.container {
    position: relative;
}
```
コンテナというクラスをもつ親要素と、その中に属するボックスというクラスをもつ子要素を作りました。
```html
<div class="container">
    <div class="box">This is box!</div>
</div>
```
基準としたい親要素は`relative`にします。そして、実際に配置したい小要素は`absolute`にします。
```css
.container {
    position: relative;
}

.box {
    position: absolute;
}
```
### 2.4 固定するなら`fixed`
`fixed`を持つHTML要素は画面の端っこを基準に大きさを変えたり配置したりできます。
`fixed`を与えられたHTML要素は、元々あった場所からその姿を消します。そして、指定したところに
`fixed`を適用されたHTML要素は、固定されます。いくらスクロールしても、ずっとその場所にあります。
```css
.box {
    position: fixed;
    top: 100px;
    right: 50px;
    bottom: 80px;
    left: 60px;
}
```
### 2.5 画面内にある時はスクロールできる`sticky`
画面の端っこを基準に固定するのは`fixed`と同じです。しかし、`sticky`は`fixed`と異なり、通常フロー残ります。そのため、通常フローが画面上にある時は普通にスクロールできます。
下のような広告を見たことはありますか...？海外のデスクトップアプリのサイトでよくあります。
![スクロールしても画面の上に残る sticky の帯](../../../blog-images/31-position/sticky.gif)

## 3 `top`,　`right`,　`bottom`,　`left`で位置を指定する
`top`,　`right`,　`bottom`,　`left`とその数値を記述することで、「**どの方向に**、**どれだけ**移動するか」を設定できます。

**コード**
```css:style.css
.box {
    position: relative;
    top: 50px;
    left: 100px;
}
```

なぜこのように動くかは後で話します。とにかく、`top`や`left`というプロパティによって`<div class="box">this is box!</div>`というhtml要素が動いた、ということだけ理解してもらえたらokです！

**結果**
![結果の画面 This is box!](../../../blog-images/31-position/relative-result.png)
