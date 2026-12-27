---
title: グラデーション
genre: web
---

## 直線のグラデーション
![linear-gradient の図](../../../blog-images/web-21-gradation/linear-gradient.png)
*linear-gradient.png · Mozilla Contributors · CC BY-SA 2.5 · [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)*

### グラデーションの方向
`linear-gradient` 関数の最初の引数で、グラデーションの方向を決める。

| 最初の引数 | 方向 |
| --- | --- |
| `NUM+deg` | 任意の角度 |
| `to top` | 上へ向かう |
| `to top right` | 右上角へ向かう |
| `to right` | 右へ向かう |
| `to bottom right` | 右下へ向かう |
| `to bottom` | 下へ向かう |
| `to bottom left` | 左下角へ向かう |
| `to left` | 左へ向かう |
| `to top left` | 左上角へ向かう |
### 色
`linear-gradient` 関数の引数は、方向のあとに色 (`rgb` など) を並べる。
### 位置

`linear-gradient` 関数の引数で、色ごとに位置を付けられる。

| 引数 | 意味 |
| --- | --- |
| `方向, 色 0%, 色 50%, 色 100%` | 設定した方向によって0%と100%の位置が決まる |
| `方向, 色 0, 色 1em, 色 2em` | 位置を長さで書く |
| `方向, 色, 色, 色` | 位置を明示せず色だけ並べた場合、自動で均等に色を割り当てる |
## 円形・楕円形のグラデーション
### 形状
前提として、**正円**か**楕円**かは`( )`内の最初の引数で設定することができる。
    **正円**なら`circle`と、**楕円**なら`ellipse`と書く。どちらも書かなかった場合は`ellipse`、つまり**楕円**が適用される。
| `radial-gradient` 関数の最初の引数 | 形状 |
| --- | --- |
| `ellipse ...` | 楕円 |
| `circle ...` | 正円 |
これ以降、`ellipse`と`circle`をまとめて`形状`と表すことにする。
### サイズ
正円あるいは楕円の**サイズ**
それではまず、グラデーションする正円あるいは楕円の**サイズ**を指定する方法を紹介する。
下に、**サイズ**関連のコードを一通り示す。各行の下に`/* */`で挟まれたコメントがあるので、それを読んでほしい。
| `radial-gradient` 関数の引数 | 意味 |
| --- | --- |
| `形状 closest-side ...` | 正円or楕円が、最も近い辺に内接する |
| `形状 farthest-side ...` | 正円or楕円が、最も遠い辺に内接する |
| `形状 closest-corner ...` | 正円or楕円が、最も近い頂点に接する |
| `形状 farthest-corner ...` | 正円or楕円が、最も遠い頂点に接する |
| `形状 NUM+UNIT ...` | 長さで指定する |
| `形状 NUM% ...` | 割合で指定する |
次に、それらのコードを実際のグラデーションと比較しながら見てみよう。
![closest-side](../../../blog-images/web-21-gradation/closest-side.png)*closest-side*
![farthest-side](../../../blog-images/web-21-gradation/farthest-side.png)*farthest-side*
![closest-corner](../../../blog-images/web-21-gradation/closest-corner.png)*closest-corner*
![farthest-corner](../../../blog-images/web-21-gradation/farthest-corner.png)*farthest-corner*

中心の位置は、`radial-gradient` 関数の引数に `at` を付けて書く。

| `radial-gradient` 関数の引数 | 中心の位置 |
| --- | --- |
| `形状 サイズ at top ...` | 上辺の中心 |
| `形状 サイズ at top right ...` | 右上 |
| `形状 サイズ at right ...` | 右辺の中心 |
| `形状 サイズ at bottom right ...` | 右下 |
| `形状 サイズ at bottom ...` | 下辺の中心 |
| `形状 サイズ at bottom left ...` | 左下 |
| `形状 サイズ at left ...` | 左辺の中心 |
| `形状 サイズ at top left ...` | 左上 |
| `形状 サイズ at center ...` | 中心 |
| `形状 サイズ NUM+UNIT, 色 場所, 色 場所` | 水平・垂直方向の半径を空白文字で区切って、単位付きで書く |
| `形状 サイズ NUM%, 色 場所, 色 場所` | 水平・垂直方向の半径を空白文字で区切って書く。値は親ボックスの幅と高さに対する割合 |
![at で中心の位置を変えた円形グラデーション](../../../blog-images/web-21-gradation/at-position.png)

繰り返すグラデーションには `repeating-linear-gradient` 関数と `repeating-radial-gradient` 関数を使う。
# issues
radial-gradientのサイズの写真、長方形を明示すべき。
`radial-gradient` 関数の引数 `形状 NUM+UNIT ...` と `形状 NUM% ...` を理解する
