---
title: data -py
genre: programming
---

### combine str

**python**

```python
s = 'aaa' + 'bbb' + 'ccc'
```

- **process of data**
    - posession of data
        - 配列
            
            n次元配列。ベクトル。線形代数復習。
            
        - リスト
            
            数珠繋ぎで管理。
            
            データ：ポインタ
            
            ポインタの中にメモリアドレス。ハードやらな。
            
        - キュー・スタック
            
            キュー：FIFO
            
            スタック：LIFO
            
        - 木構造
            
            graph theory
            
            - 完全二分木
                
                それぞれ2つの子。
                
            - 二分探索木
                
                左の子<親<右の子
                
            - ヒープ木
                
                [親<子]が常に成立
                
                or
                
                [子<親]が常に成立
                
    - search of data
        - 線形探索法
            
            前から順々にチェックしていく。
            
        - 2分探索法
            
            昇順・降順
            
    - organization of data

“文字列”

変数を埋め込みたいところに{変数}

埋め込み->f”もじれつ”

**primitive<->key-value set**



Dynamic typing or Static typing



**Dynamic**

js, , 

**Static**

c(c++), ts, :c#


## data_type and data_structure

- newly define
- delete
- add
- pick up

<aside>
 【鉄則】情報工学において、数の数え方は0,1,2,3,4,…

</aside>

```python
### 1.1 define a new list
### list_name = [element, element, ...(empty-possible)]
		list_a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
		list_b = []

### 1.2 enter a
### list_name = [a-1:b] → a, ..., b
list_c = a[1:5]
print(list_c)
#returns [2, 3, 4, 5]

### 1.3 
```

```python
### 1.1 define a new dictionary 
### dictionary_mame = {key:value, key:value, ...}

dict = {"apple":1, "orange":2, "banana":3}

### 1.2 enter a key and return the corresponding value
### dictionary_name[key]

dict["apple"]
var = dict["apple"]
print(var)
# ->returns 1

### 1.3.1 add a new key [dict_name]

dict["peach"] = 4
print(dict)

### 1.3.2 add a new value

dict = {"apple":1, "orange":2, "banana":3}
dict.setdefault("peach", 4)
print(dict)

### 1.4 add a dictionary within a dictionary [dictionary1]

dict_A = {"apple":1, "orange":2, "banana":3}
dict_B = {"peach":4, "cherry":5, "melon":6}
dict_A["dict"] = dict2
print(dict1)

# ------------------------------------------------------
# ------------------------------------------------------

### 2.1 keys method ["key_name" in dictionary_name.keys()]

print("orange" in mydict.keys())
# returns "true"
print("grape" in mydict.keys())
# returns "false"

### 2.2 values method ["key_name" in dictionary_name.values()]

print("2" in mydict.values())
# returns "true"
print("100" in mydict.values())
# returns "false"
```

```python
### 波括弧で辞書を空にする
dict1 = {'Apple':100, 'Banana':200, 'Grape':500}
dict2 = dict1
print(dict1)
#　{'Apple': 100, 'Banana': 200, 'Grape': 500}
print(dict2)
# {'Apple': 100, 'Banana': 200, 'Grape': 500}

dict1 = {}
print(dict1)
# { }
print(dict2)
# {'Apple': 100, 'Banana': 200, 'Grape': 500}

### clearメソッドで辞書を空にする
dict1 = {'Apple':100, 'Banana':200, 'Grape':500}
dict2 = dict1
print(dict1)
#　{'Apple': 100, 'Banana': 200, 'Grape': 500}
print(dict2)
# {'Apple': 100, 'Banana': 200, 'Grape': 500}

dict1.clear()
print(dict1)
# { }
print(dict2)
# { }
```

プリミティブ型

各言語にデフォルトで登録されているデータ型の内、基本的だと見なされるもの。

Javaにおいて、

int型は整数を入れられるだけ->プリミティブ型である。

integer型は整数を入れられる以外にも色々できる->プリミティブ型ではない。

- **list_of_data-type**
    - 数値型
    - 関数型
    - 整数型
    - byte
    - short
    - int
    - long
    - 浮動小数点数型
    - float
    - double
    - 文字列型
    - string
    - char
    - 真偽値型
    - boolean
    - オブジェクト型
    - object
    - class
    - 配列型
    - array
    - ポインタ型pointer
    - 列挙型（enum）
    - 構造体型（struct）
    - 共用体型（union）
    - void型ヌルポインタ型
    - ヌルポインタ型：ポインタ型のうち、値がNULLであるものです。NULLは、何も指していないことを表します。
    - 可変長引数型
    可変長引数型：関数の引数に、個数が決まっていない引数を指定するためのデータ型です。C言語やC++などで使われます。
    - 文字型
    文字型：char型があります。文字列型と同じように1つの文字を表現することができますが、文字列型とは異なり、1文字しか格納することができません
    - ファイル型
    ファイル型：ファイルを操作するためのデータ型です。C言語などで使われます。
- Primitive -immutable
    - [文字列](https://developer.mozilla.org/ja/docs/Glossary/String)
    - [数値](https://developer.mozilla.org/ja/docs/Glossary/Number)
    - [長整数](https://developer.mozilla.org/ja/docs/Glossary/BigInt)
    - [論理値](https://developer.mozilla.org/ja/docs/Glossary/Boolean)
    - [undefined](https://developer.mozilla.org/ja/docs/Glossary/Undefined)
    - [シンボル](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/Symbol)
    - [null](https://developer.mozilla.org/ja/docs/Glossary/Null)
- Object -mutable
    
    collection of properties {key:value}
    
    object_name = {key: value}
    
    new Object{key: value}
    
    objectは設計図。newでインスタンスを作って使う->クラスみたい。
    
    - function
        
        `()`をつけると呼び出せる
        
        我々が関数と思っているものは、厳密には**関数が入った変数**
        
        関数定義とは、新しい関数を作り、それを変数に入れる作業
        
    - 


An object is a property, i.e., a set of key (string or Symbol) and value (any data) properties. 

1つのオブジェクトは複数のプロパティを持てるため、1つのオブジェクトで多種多様な値を表現できます。

今までも登場してきた、配列や関数などもオブジェクトの一種です。 JavaScriptには、あらゆるオブジェクトの元となる`Object`というビルトインオブジェクトがあります。 ビルトインオブジェクトは、実行環境にあらかじめ定義されているオブジェクトのことです。 というビルトインオブジェクトはECMAScriptの仕様で定義されているため、あらゆるJavaScriptの実行環境で利用できます。

この章では、オブジェクトの作成や扱い方、`Object`というビルトインオブジェクトについて見ていきます。

**[コラム] `const`は定数ではない**

`const`は「再代入できない変数」を定義する変数宣言であり、必ずしも定数を定義するわけではありません。 定数(一度定義した名前（変数名）が常に同じ値を示すもの)

JavaScriptでも、`const`宣言によって定数に近い変数を定義できます。 次のように、宣言によって定義した変数を、変更できないプリミティブな値で初期化すれば、それは実質的に定数です。 プリミティブな値とは、数値や文字列などオブジェクト以外のデータです（詳細は「[データ型とリテラル](https://jsprimer.net/basic/data-type/)」の章で解説します）。

```
// TEN_NUMBERという変数は常に10という値を示す
const TEN_NUMBER = 10;
```

しかし、JavaScriptではオブジェクトなども`const`宣言できます。 次のコードのように、オブジェクトという値そのものは、初期化したあとでも変更できます。

```
// `const`でオブジェクトを定義している
const object = {
    key: "値"
};
// オブジェクトそのものは変更できてしまう
object.key = "新しい値";

```

このように、`const`で宣言した変数が常に同じ値を示すとは限らないため、定数とは呼べません （詳細は「[オブジェクト](https://jsprimer.net/basic/object/#const-and-object)」の章で解説します）。

また`const`には、変数名の命名規則はなく、代入できる値にも制限はありません。 そのため、宣言の特性として「再代入できない変数」を定義すると理解しておくのがよいでしょう。

---

# evaluation of value

値の評価とは、入力した値を評価してその結果を返すことを示しています。 たとえば、次のような値の評価があります。

- `1 + 1` という式を評価したら `2` という結果を返す
- `bookTitle` という変数を評価したら、変数に代入されている値を返す
- `const x = 1;`という文を評価することで変数を定義するが、この文には返り値はない

---

# primitive

Why do we need to type data?

### JS

[Primitive - MDN Web Docs Glossary: Definitions of Web-related terms | MDN](https://developer.mozilla.org/en-US/docs/Glossary/Primitive)

```jsx
String.
```

### 

### 

### c

| void |  |
| --- | --- |
| int | 整数型 |
| double | 倍精度浮動小数点型 |
| bool | ブール型 |
| char | 文字型 |
| float | 単精度浮動小数点型 |
| struct | 構造体型 |
| union | 共用型 |
| enum | 列挙型 |
- short、long、unsigned、signed型修飾子と組み合わせて、変数のバイト長や値の範囲
    
    型なし	void	void型	ー	ー文字列	(unsigned) char	(符号なし)文字型	1	0~255signed char	符号付き文字型	1	-128~127整数型	unsigned short int	符号なし短整数型	2	0～65535(signed) short int	(符号付き)短整数型	2	-32768～32767unsigned int	符号なし整数型	4	0～4294967295(signed) int	(符号付き)整数型	4	-2147483648～2147483647unsigned long int	符号なし長整数型	4	0～4294967295(signed) long int	(符号付き)長整数型	4	-2147483648～2147483647unsigned long long int	符号なし長長整数型	8	0～18446744073709551615(signed) long long int	(符号付き)長長整数型	8	-9223372036854775808～9223372036854775807浮動小数点型	float	単精度浮動小数点型	4	最小の正の数：1.175494e-38最大値：3.402823e+38double	倍精度浮動小数点型	8	最小の正の数：2.225074e-308最大値：1.797693e+308変数の値を表示する方法
    

### c++

---

# Objects of JS

- console
    
    consoleに表示する
    
    console.log 、 `[console.info](http://console.info/)` 、 console.warn 、 console.error
    
- document
- promise
    
    成功したときの処理
    
    `then()`
    
    失敗したときの処理
    
    `catch()`

---

# key-value set

### JS(object)

```jsx
var AAA = {
		key1: "value1",
		key2: "value2",
		key3: "value3",
};
```

### (dict)

$$
list \supset dict
$$

```python
list = ["a", "b", "c", ..., "n"]
dict = ["element"]

# index of Nth element
# 
dict[n]

# Method 1
AAA = {
		""
}

# Method 2
BBB = dict("key1"="value1", "key2"="value2", "key3"="value3")

リスト内包表記では条件文を後ろにかけます。条件文は`if`キーワードを使います。以下は、条件文を使った例です。

```python
my_list = ["a", "b", "c", "d", "e", "f"]

# 偶数の要素だけを含む pairs リスト
pairs = [my_list[i:i+2] for i in range(0, len(my_list), 2) if i % 2 == 0]

print(pairs)
```

この例では、`if i % 2 == 0` という条件文が追加されています。これにより、`my_list` の偶数番目の要素だけを含む `pairs` リストが生成されます。条件文は、リスト内包表記内で要素を生成する際に特定の条件を満たす要素だけを含めるために使用されます。
```

---

# opration of data-collection

定義する方法

参照する方法

編集（追加・削除）

# define

| array | use as a variable multiple values of same type |
| --- | --- |
| list | use as a variable multiple values of same type
and
can be easily modified and deleted |

### js(no distinguishment between array and list

JSは**配列とオブジェクト**です。

インデックスをキーにして、その要素を参照、代入

オブジェクト(連想配列orハッシュ)は**プロパティ（property:属性）**を元に参照・代入

プロパティ（次章で詳しく説明します）と値をコロン(:)でつないだ組み合わせ

カンマ区切りで列挙、全体を波括弧({ })で囲むことで表現します

この表記方法を、**オブジェクトリテラル**といいます。

![Untitled](../../../../../images/untitled.png)

```jsx
/*
1. 
can contain a mix of different data types
*/
// array-constructor
const arrayConstructor = new Array('リンゴ', 'バナナ', 'イチゴ');

// array-literal
const array = ['リンゴ', 'バナナ', 'イチゴ'];

console.log( array1 );
console.log( array2 );	

/*
2. typed-arrays
cannot obtain
*/
```

**resizable**

When those characteristics are undesirable, use [typed arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays) instead.)

array elements cannot be accessed using arbitrary strings as indexes, but must be accessed using nonnegative integers (or their respective string form) as indexes.

typed arrays

### 

```java
List<string> list = new ArrayList<string>(){
    {
         add("Apple");
         add("Orange");
         add("Melon");
    }
};
</string></string>
```

# refer

```jsx
/*
refer to the property
ブラケット記法は、プロパティ名に変数を与えることができます。ループなど動的にプロパティ名を変更したい場合
ドット記法ではできません。
*/

	// dot notation
	object_name.property_name

	// barket noation
	object_name['property_name']

// add a new element
	// dot notation
	object_name.property_name = new_key

	// braket noation
	object_name['property_name'] = new_key

// delete element
	delete varibale_name.property_name;
```

# edit(add/delete)

| push | add element to array |
| --- | --- |
| splice | delete element of array |
|  |  |
