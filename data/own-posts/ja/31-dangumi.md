---
title: 内容
---

## テキスト・レイアウト関連
### 段組
#### 段組の列数・列幅
```
column-width:
column-count:
column: WIDTH COUNT:
```
#### 段組の
```
window:
orphans:
```

```
column-gap
```
段組みをまたがる要素の指定
```
column-span:
column-fill:
```

罫線(`column-rule`)
```
column-rule-style:
column-rule-width:
column-rule-color:
column-rule
```

## 文字関連
```
font-family:
font-style:
```
### `font-variant-`
```
font-variant-caps:
font-variant-numeric:
font-variant-alternates:
font-variant-ligatures:
font-variant-east-asian:

```
### フォントの大きさ、太さ、幅
```
font-size:
font-size-adjust:
font-weight
```
### フォント装飾
#### 影をつける
```
text-shadow:
text-emphasis:
```
### リスト関連
```
list-style-image:
list-style-position:
list-style-type:
```
```
list-style-
```

---

## Webフォント定義 (`@font-face`)

```css:style.css
@font-face {
  font-family: "Trickster";
  src:
    local("Trickster"),
    url("trickster-COLRv1.otf") format("opentype") tech(color-COLRv1),
    url("trickster-outline.otf") format("opentype"),
    url("trickster-outline.woff") format("woff");
}
```

---

## Orphans & Widows（詳細）

- orphan and widow
    
    「**orphan（オーファン）**」と「**widow（ウィドウ）**」は、主に**文章のレイアウトやタイポグラフィ（組版）**の用語として使われる言葉です。どちらも、ページや段落の改行によって、**文章の見栄えが悪くなる現象**を指します。
    
    ---
    
    ### 👶 orphan（孤児）
    
    - **段落の最初の行だけがページや段の最後に残ってしまう状態。**
    - つまり、「段落の1行目がページの一番下にポツンと現れ、続きが次のページに続く」という不自然な配置。
    - ❌ 読みにくく、段落の流れがわかりにくくなる。
    
    🔽 例（ページ末）：
    
    ```
    これは孤児の例です。
    -------------------------
    | 一番下の行（1行目）     | ← orphan
    -------------------------
    | （ページめくる）        |
    | ここから段落の続き…     |
    
    ```
    
    ---
    
    ### 👵 widow（未亡人）
    
    - **段落の最後の行だけが次のページや段に送られてしまう状態。**
    - 「段落の残りはすべて前のページにあり、最後の短い1行だけが次のページの上に浮いてしまう」ケース。
    - ❌ 読者にとって視覚的に不自然で、構造が途切れて見える。
    
    🔼 例（ページ先頭）：
    
    ```
    -------------------------
    | ここから段落の続き…     |
    | （1行だけ）             | ← widow
    -------------------------
    
    ```
    
    ---
    
    ### ✅ なぜ問題？
    
    - **文章の流れが途切れて感じられ、視認性や可読性が損なわれる。**
    - 美しいレイアウトを保つために、DTPやWebデザイン、ワードプロセッサなどではこれを**自動的に調整**する機能がある（「孤児/未亡人を避ける」設定など）。
    
    ---
    
    ### 🧠 補足
    
    - 英語圏では定義が逆になることもあるので注意（widow/orphanの使い分けが曖昧な場合もあります）。
    - CSSでも `orphans` や `widows` というプロパティがあり、印刷スタイルにおいて制御可能です（例：`orphans: 2; widows: 2;`）。
    
    ---
    
    知りたい場面（DTP、Web、Wordなど）に応じて具体例も出せるので、必要なら教えてください！
