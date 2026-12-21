---
title: Ruby
genre: programming
---

## ruby

<img width="2388" height="1668" alt="Image" src="https://github.com/user-attachments/assets/8dda570b-7e7d-4f45-949d-1af29912d11a" />
- グローバル変数をメソッド内で変更して出力させるのは問題ないのか
- 演算子一覧を把握する、JSとどう違うのか、という視点で。
- 複数の変数に代入するにはどうすればいいのか
- ビルトイン関数を全て把握する
- ビルトインクラスを全て把握する
- `split`引数がなかったらホワイトスペース(タブ/スペース)をdelimiterとして切り刻む。
- `map`
- `push`: Arrayのメソッド．
ブロックは，JavaScriptで言うところの無名関数だ．一般的にはラムダ関数と呼ばれることが多いらしい．
以下の例文がわかりやすい
**JavaScript (匿名関数)**
```javascript
const numbers = [1, 2, 3, 4];
const doubled = numbers.map(function(num) {
return num * 2;
});
console.log(doubled); // 出力: [2, 4, 6, 8]
```
**Ruby (ブロック)**
```ruby
numbers = [1, 2, 3, 4]
doubled = numbers.map { |num| num * 2 }
puts doubled # 出力: [2, 4, 6, 8]
```
#### そもそもなぜラムダ関数がいるのか
匿名関数（ラムダ関数）は、以下の理由で重要です。
1. **簡潔で読みやすいコード**
- 一行で関数を定義でき、コードが簡潔になり、冗長さを減らして読みやすくなります。
1. **関数型プログラミングの活用**
- 関数が第一級オブジェクトである関数型プログラミングにおいて、匿名関数は高階関数や`map`、`filter`などの操作に便利です。
1. **局所的なスコープ**
- 短期間でしか使わない関数をその場で定義でき、グローバルスコープやモジュールスコープを汚さずに済みます。
1. **短い単一用途の関数に最適**
- 単純な処理の場合、名前付き関数を定義するよりも匿名関数を使う方が簡潔で効率的です。
1. **柔軟性の向上**
- 他の関数に引数として関数を渡す際、匿名関数を使うことで柔軟に処理を変更できます。
1. **関数名不要**
- 再利用しない関数の場合、名前をつけずに匿名関数を使うことでコードがすっきりします。
1. **実行速度の向上**
- 簡単な処理であれば、名前付き関数を定義するよりも匿名関数を使った方が速くなることがあります。
1. **コールバック関数での利便性**
- 非同期処理などでコールバック関数を使う際、匿名関数を使うことでコードが簡潔になります。
まとめると、匿名関数は一度きりの使用や小さなスコープでの利用において、コードの簡潔さや柔軟性を高め、冗長な定義を避けるために便利です。
組み込み関数を列挙してみた．
* `map` `push`など，ChatGPTがよく吐くメソッドがない．どこにあるのか？
* もしかしてクラスやラッピングされたオブジェクトのメンバ関数としてのみ使えるメソッドなのか？
→調べたら，まさにその通りだった．
組み込み関数に加えて，クラスに付随するメソッドも学習しよう！
関数名 | 説明
-- | --
Array | 配列を作成する。
Float | 浮動小数点数を作成する。
Integer | 整数を作成する。
String | 文字列を作成する。
at_exit | プログラム終了時に呼ばれるブロックを登録する。
autoload | モジュールやクラスを遅延読み込みする。
binding | 現在の実行環境を返す。
caller | 現在のスタックトレースを返す。
catch | 範囲内でのthrowを捕える。
chop | 文字列の末尾の1文字を削除する。
chop! | 文字列の末尾の1文字を削除（破壊的変更だから`!`をつけている）。
chomp | 改行コードを削除する。
chomp! | 改行コードを削除（破壊的変更）。
eval | 文字列をRubyコードとして評価する。
exec | 新しいプログラムを実行する。
exit | プログラムを終了する。
exit! | 強制的にプログラムを終了する。
fail | 例外を発生させる（raiseのエイリアス）。
fork | 新しいプロセスを作成する。
format | 文字列にフォーマットを適用する。
gets | 標準入力から1行を取得する。
global_variables | グローバル変数の一覧を返す。
gsub | 文字列の部分を置換する。
gsub! | 文字列の部分を置換（破壊的変更）。
iterator? | オブジェクトがイテレータであるかを判定する。
lambda | ラムダ関数を作成する。
load | Rubyスクリプトを読み込む。
local_variables | ローカル変数の一覧を返す。
loop | 無限ループを実行する。
open | ファイルやリソースを開く。
p | オブジェクトを評価して出力する（デバッグ用）。
print | 文字列を標準出力に表示する。
printf | フォーマットされた文字列を標準出力に表示する。
proc | Procオブジェクトを作成する。
putc | 1文字を標準出力に表示する。
puts | 文字列を標準出力に表示し、改行する。
raise | 例外を発生させる。
rand | 乱数を生成する。
readline | 標準入力から1行を取得する（getsと同様）。
readlines | ファイルを1行ずつ読み込んで配列で返す。
require | ライブラリやファイルを読み込む。
select | 複数のIOオブジェクトのうち、読み書き可能なものを監視する。
sleep | 指定された秒数だけ処理を停止する。
split | 文字列を分割して配列にする。
sprintf | フォーマットされた文字列を返す。
srand | 乱数生成のシード値を設定する。
sub | 文字列の最初の部分を置換する。
sub! | 文字列の最初の部分を置換（破壊的変更）。
syscall | システムコールを行う。
system | 外部コマンドを実行する。
test | ファイルテストを行う。
trace_var | 変数の変更を監視する。
trap | シグナルを受け取った時の処理を設定する。
untrace_var | 変数の監視を解除する。
「複数の変数に割り当てる」
```ruby
n, r = gets.split.map(&:to_i) # 複数
n = gets.chomp # 一つ
```
クラスメソッドとオブジェクトメソッド
[Qiitaの記事](https://qiita.com/tbpgr/items/56eb65c0ea5882abbb07)
### `&` や `&:` がわからない
[自分のサイトの該当箇所](https://yunaimatsu.com/b/lang/f/ruby/stx-v-method)で解説済みだった．
書いている当時もよくわかっていなかったので，ここで潰せてよかった．
`Proc`の挙動についてもまとめる必要がありそう．
「急がば回れ」，Rubyのドキュメントをもう一度読む．
#### `&`は最後の引数につきうる．それはブロックを表す．
```ruby
def example_method(&block)
block.call("Hello")
end
example_method { |greeting| puts "#{greeting}, world!" }
# Output: Hello, world!
```
#### `&:`はショートハンド
array.map(&:メソッド名)の(&:メソッド名)部分は:メソッド名.to_proc.callを省略した形，らしい．
[**Qiitaの記事**](https://qiita.com/k-penguin-sato/items/420d7487b28b5d58cac4)
##### `&:`を使うバージョン
```ruby
words = ["hello", "world"]
capitalized_words = words.map(&:capitalize)
puts capitalized_words
# Output: ["Hello", "World"]
```
##### `&:`を使わないバージョン
```ruby
words = ["hello", "world"]
capitalized_words = words.map { |word| word.capitalize }
puts capitalized_words
# Output: ["Hello", "World"]
```
型変換メソッド集(ChatGPTが吐いてくれた)
In Ruby, the `to_*` methods are a family of conversion methods that transform objects into a specific data type. These methods are used to ensure that input is of a certain type or can be converted into that type. Here is a list of commonly used `to_*` methods:
#### Common Ruby `to_*` Methods:
1. **`to_s`**  
Converts an object to a string.  
```ruby
123.to_s   # => "123"
:symbol.to_s   # => "symbol"
```
1. **`to_i`**  
Converts an object to an integer.  
```ruby
"42".to_i   # => 42
"42abc".to_i   # => 42
```
1. **`to_f`**  
Converts an object to a floating-point number.  
```ruby
"3.14".to_f   # => 3.14
"abc".to_f    # => 0.0
```
1. **`to_a`**  
Converts an object to an array.  
```ruby
(1..3).to_a   # => [1, 2, 3]
nil.to_a      # => []
```
1. **`to_h`**  
Converts an object to a hash.  
```ruby
[[:a, 1], [:b, 2]].to_h   # => {:a => 1, :b => 2}
nil.to_h                  # => {}
```
1. **`to_sym`**  
Converts a string to a symbol.  
```ruby
"key".to_sym   # => :key
```
1. **`to_c`**  
Converts an object to a complex number.  
```ruby
"3.0".to_c   # => (3.0+0i)
```
1. **`to_r`**  
Converts an object to a rational number.  
```ruby
"2.5".to_r   # => (5/2)
```
1. **`to_enum` or `enum_for`**  
Converts an object to an enumerator.  
```ruby
(1..5).to_enum   # => #<Enumerator: 1..5>
```
1. **`to_proc`**  
Converts an object (typically a symbol) to a `Proc`.  
```ruby
:upcase.to_proc   # => #<Proc:0x...>
["a", "b"].map(&:upcase)   # => ["A", "B"]
```
1. **`to_yaml` (requires `yaml` library)**  
Converts an object to a YAML string.  
```ruby
require 'yaml'
{a: 1}.to_yaml   # => "---\n:a: 1\n"
```
1. **`to_json` (requires `json` library)**  
Converts an object to a JSON string.  
```ruby
require 'json'
{a: 1}.to_json   # => "{\"a\":1}"
```
#### Validating Input with `to_*` Methods
You can use these methods to ensure inputs are of the correct type or raise exceptions if conversion is not possible. For example:
```ruby
def ensure_integer(input)
Integer(input)  # This raises ArgumentError if input cannot be converted.
rescue ArgumentError
nil
end
puts ensure_integer("42")   # => 42
puts ensure_integer("abc")  # => nil
```
These methods are especially useful for sanitizing or transforming inputs in web applications, scripts, or APIs.
Rubyの競プロにおける入力の受け取り方
[**Qiitaの記事**](https://qiita.com/jag_507/items/db8f96568e883d6058be)
### Ruby標準の方法で2D配列を生成する方法
固定値で初期化
```ruby
rows = 3
cols = 4
array = Array.new(rows) { Array.new(cols, 0) }
puts array.inspect
# => [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
```
注意: 値の共有を回避する
2D配列を生成するとき、配列を直接指定するとすべての行が同じ配列を共有してしまいます。
```ruby
array = Array.new(3, Array.new(4))
array[0][0] = 1
puts array.inspect
# => [[1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]] (共有されている)
```
これを避けるには、ブロックを使って各行を独立した配列にする必要があります。
```ruby
array = Array.new(3) { Array.new(4, 0) }
array[0][0] = 1
puts array.inspect
# => [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
```
### 処理の指針
* 最大値とか，最小値とかを出す時は，全て列挙してその中から最大値/最小値を返す．それをやるためのコンピュータ．
やっぱり`map`がわからん
```ruby
array.map { |element| block }
```
`array`の要素`element`に処理`block`を施す．
```ruby
(0..4).map {|i| i*i }                               # => [0, 1, 4, 9, 16]
{foo: 0, bar: 1, baz: 2}.map {|key, value| value*2} # => [0, 2, 4]
```
**クエリ方法**
これらのメソッドは、要素そのもの以外のEnumerableに関する情報を返します：
- **member?**（**include?**としてエイリアス）：self == objectの場合はtrueを返し、それ以外はfalseを返します。
- **all?**：すべての要素が指定された基準を満たす場合はtrueを返し、それ以外はfalseを返します。
- **any?**：いずれかの要素が指定された基準を満たす場合はtrueを返し、それ以外はfalseを返します。
- **none?**：いずれの要素も指定された基準を満たさない場合はtrueを返し、それ以外はfalseを返します。
- **one?**：正確に1つの要素が指定された基準を満たす場合はtrueを返し、それ以外はfalseを返します。
- **count**：引数またはブロックによる基準に基づいて、要素の数を返します。
- **tally**：各要素の出現回数をカウントした新しいHashを返します。
**取得方法**
これらのメソッドは、Enumerableを変更することなく、そのエントリを返します：
- **最初、最後、またはすべての要素**：
- **to_a**（**entries**としてエイリアス）：すべての要素を返します。
- **first**：最初の要素または先頭の要素を返します。
- **take**：指定された数の先頭の要素を返します。
- **drop**：指定された数の末尾の要素を返します。
- **take_while**：指定されたブロックに基づいて先頭の要素を返します。
- **drop_while**：指定されたブロックに基づいて末尾の要素を返します。
- **最小値および最大値の要素**：
- **min**：#<=>または指定されたブロックによって最小の値を持つ要素を返します。
- **max**：#<=>または指定されたブロックによって最大の値を持つ要素を返します。
- **minmax**：最小と最大の要素を含む2つの要素のArrayを返します。
- **min_by**：指定されたブロックに基づいて最小の要素を返します。
- **max_by**：指定されたブロックに基づいて最大の要素を返します。
- **minmax_by**：指定されたブロックに基づいて最小と最大の要素を返します。
- **グループ化、スライス、および分割**：
- **group_by**：要素をグループに分けたHashを返します。
- **partition**：指定されたブロックに基づいて2つの新しい配列に分割された要素を返します。
- **slice_after**：指定されたオブジェクトまたはブロックに基づいてselfのパーティションからなる新しいEnumeratorを返します。
- **slice_before**：指定されたオブジェクトまたはブロックに基づいてselfのパーティションからなる新しいEnumeratorを返します。
- **slice_when**：指定されたブロックに基づいてselfのパーティションからなる新しいEnumeratorを返します。
- **chunk**：指定されたブロックに基づいてチャンクに整理された要素を返します。
- **chunk_while**：指定されたブロックに基づいてチャンクに整理された要素を返します。
**検索およびフィルタリング方法**
これらのメソッドは、指定された基準を満たす要素を返します：
- **find**（**detect**としてエイリアス）：ブロックによって選択された要素を返します。
- **find_all**（**filter, select**としてエイリアス）：ブロックによって選択された要素を返します。
- **find_index**：指定されたオブジェクトまたはブロックによって選ばれた要素のインデックスを返します。
- **reject**：ブロックで拒否されなかった要素を返します。
- **uniq**：重複しない要素を返します。
**ソート方法**
これらのメソッドは、ソートされた順序で要素を返します：
- **sort**：#<=>または指定されたブロックによってソートされた要素を返します。
- **sort_by**：指定されたブロックによってソートされた要素を返します。
**反復処理方法**
これらのメソッドは、各要素に対してブロックを繰り返し適用します：
- **each_entry**：各要素に対してブロックを呼び出します（**each**とは少し異なります）。
- **each_with_index**：各要素とそのインデックスをブロックで呼び出します。
- **each_with_object**：各要素と指定されたオブジェクトをブロックで呼び出します。
- **each_slice**：重ならないスライスを順番にブロックで呼び出します。
- **each_cons**：重なるスライスを順番にブロックで呼び出します（**each_slice**とは異なります）。
- **reverse_each**：各要素を逆順でブロックに渡します。
**その他のメソッド**
- **collect**（**map**としてエイリアス）：ブロックで返されたオブジェクトを返します。
- **filter_map**：ブロックで返された真偽値がtrueのオブジェクトを返します。
- **flat_map**（**collect_concat**としてエイリアス）：ブロックで返されたフラットなオブジェクトを返します。
- **grep**：指定されたオブジェクトまたはブロックで選ばれた要素を返します。
- **grep_v**：指定されたオブジェクトまたはブロックで選ばれた要素を返します（grepの反対）。
- **inject**（**reduce**としてエイリアス）：すべての要素を組み合わせて作成されたオブジェクトを返します。
- **sum**：要素の合計を返します。
- **zip**：他のenumerableの要素と組み合わせ、nタプルを返すか、各要素に対してブロックを呼び出します。
- **cycle**：各要素に対して繰り返しブロックを呼び出します。
### Summary of Common Enumerable Types in Ruby
#### リテラル
- Array
- Hash
- Range
- String
#### クラスから生成する系
- Set (from `Set` library)
- Enumerator
- Dir (Directory entries)IO (Input/Output)
- File (when reading content)
- Time (in conjunction with a range)
- Custom Classes (that implement each)

## ruby/main

### 0. 書法(`otg-*`)
細かい書法について解説します．
* `[**書法**](/b/lang/f/ruby/otg-notation)`i
* `[**命名規則**](/b/lang/f/ruby/otg-naming)`

### 1. シンタクス(`stx-*`)
具体的なコードについて解説します．
#### 1.1. 動詞(`stx-v-*`)
処理についてまとめています．
##### `[**メソッド**](/b/lang/f/stx-v-method)`
##### `[**演算子**](/b/lang/f/stx-v-operator)`

#### 1.2. 名詞(`stx-n-*`)
つまり，メソッド(動詞)の処理の対象になるデータのことを表します．
##### 宣言

##### データ型

### 2. 制御構文(`ctl-*`)
シンタクスで学んだ諸事項を，実際の処理フローに落とし込むためのものです．
これによって綺麗に複雑な処理をまとめることができます．
`[ブロック](/b/lang/f/ruby/ctl-block)`
`[条件分岐](/b/lang/f/ruby/ctl-conditionalbranch)`
* `if`文
#### 2.2. `while`文

### 3. パッケージング(`pkg-*`)

## ruby/overview

これらの**インスタンス**はどちらも同じ**クラス**から派生しています。しかし、それらは各々独自の特徴を持っています。
第一に、それぞれのオブジェクトは独自の**オブジェクト識別子**(略してオブジェクトID)を持っています。第二に、**インスタンス変数**という、それぞれの**インスタンス**ごとに独自の値を持つ変数を定義できます。インスタンス変数にはオブジェクトの**ステート**を持つことができます。
ジュークボックスの例では、歌の中では歌のタイトルがインスタンス変数としてあるだろう。
インスタンスメソッドを用意することができます。
それぞれの**メソッド**は機能の集合です。
クラスの中で呼び出すことができます。制約によってはクラスの外から呼び出すことができる。
これらのインスタンスメソッドはオブジェクトのインスタンス変数つまりオブジェクトのステートにアクセスできる。

</details>

---

### メソッドを呼びだそう
メソッドは、以下の書き方で呼び出すことができます。
 
<details>
<summary>
本文
</summary>

> メソッドはオブジェクトにメッセージを送ることで呼び出される。メッセージは、メソッドの名前に加えて、メソッドに必要なパラメータを添えたものだ。(因みに、メソッド呼び出しをメッセージという形式で表現するアイデアは、スモールトークからきている)。
オブジェクトがメッセージを受け取ったら、次に対応するクラスを調べる。
もし同じ名前のメソッドがあったら、そのメソッドが実行される。
もし見つからなかったら…そうですね、それについては後で話します。
これらのインスタンスメソッドは、代わりにインスタンス変数にアクセスすることができます。
つまり、オブジェクトのステートアクセスできるってわけです。

</details>

---

メソッド呼び出しの例

<details>
<summary>
本文
</summary>

> メソッドとメッセージの作業は複雑に聞こえるかもしれません。しかし、実際にはとても自然なことです。いくつかメソッド呼び出しを見てみましょう。例のコードの矢印は対応する表現によって返される値を表しています。

|入力|出力|
|---|---|
|`"gin joint".length`|9|
|`"Rick".index("c")`|2|
|`-1942.abs`|1942|
|`sam.play(aSong)`|"duh dum, da dum de dum ..."|
> ここでは、ピリオドの前のものが**レシーバ**と呼ばれます。そして、ピリオドの後のものが呼び出される**メソッド** です。
最初の例は文字列にその長さを尋ねています。
2つ目の例では、別の文字列に`c`という文字のインデックスを見つけるようにお願いしています。
3行目では、数値を、その絶対値を計算させています。
最後にサムに歌を演奏するようお願いしています。

</details>

---
他の言語(Java, C)との、メソッド呼び出しの違いを説明しています。関数に数値を入れてアウトプットを求める他の言語と比べ、Rubyでは常にオブジェクトを中心にメソッドが呼び出されていることが分かります。

<details>
<summary>
本文

</summary>

> It's worth noting here a major difference between Ruby and most other languages. In (say) Java, you'd find the absolute value of some number by calling a separate function and passing in that number. You might write 

```Java
number=Math.abs(number)
// Java code
```

> In Ruby, the ability to determine an absolute value is built into numbers---they take care of the details internally. You simply send the message `abs` to a number object and let it do the work.

```Ruby
number=number.abs
```

> The same applies to all Ruby objects: in C you'd write `strlen(name)`, while in Ruby it's `name.length`, and so on. This is part of what we mean when we say that Ruby is a genuine OO language.

</details>

---

## 2. Rubyの基礎文法
ここから基本的なRubyの構文について学べるそうです。

<details>
<summary>
本文
</summary>

> ## Some Basic Ruby

</details>

---

だらだら読むのは面倒だろう、という理由で、とりあえず必要な事項だけ軽くさらってくれるみたいです。詳細は18章でやってくれるそうです。
まずは、文字列どうしをくっつけるメソッドを例に、Rubyの特徴を追うこととしましょう。

<details>
<summary>
本文
</summary>

> Not many people like to read heaps of boring syntax rules when they're picking up a new language. So we're going to cheat. In this section we'll hit some of the highlights, the stuff you'll just have to know if you're going to write Ruby programs. Later, in Chapter 18, which begins on page 199, we'll go into all the gory details.
Let's start off with a simple Ruby program. We'll write a method that returns a string, adding to that string a person's name. We'll then invoke that method a couple of times.

```ruby
def sayGoodnight(name)
  result = "Goodnight, " + name
  return result
end

# Time for bed...
puts sayGoodnight("John-Boy")
puts sayGoodnight("Mary-Ellen")
```
> First, some general observations. Ruby syntax is clean. You don't need semicolons at the ends of statements as long as you put each statement on a separate line. Ruby comments start with a `#` character and run to the end of the line. Code layout is pretty much up to you; indentation is not significant.

</details>


```text
puts sayGoodnight "John-Boy"
puts sayGoodnight("John-Boy")
puts(sayGoodnight "John-Boy")
puts(sayGoodnight("John-Boy"))
```
> However, life isn't always that simple, and precedence rules can make it difficult to know which argument goes with which method invocation, so we recommend using parentheses in all but the simplest cases.

> This example also shows some Ruby string objects. There are many ways to create a string object, but probably the most common is to use string literals: sequences of characters between single or double quotation marks. The difference between the two forms is the amount of processing Ruby does on the string while constructing the literal. In the single-quoted case, Ruby does very little. With a few exceptions, what you type into the string literal becomes the string's value.
> In the double-quoted case, Ruby does more work. First, it looks for substitutions---sequences that start with a backslash character---and replaces them with some binary value. The most common of these is "\n", which is replaced with a newline character. When a string containing a newline is output, the "\n" forces a line break.

</details>

---



Samples of different names are given in Table 2.1 on page 10.

<details>
<summary>
本文
</summary>

> We promised that this section would be brief. We've got just one more topic to cover: Ruby names. For brevity, we'll be using some terms (such as class variable) that we aren't going to define here. However, by talking about the rules now, you'll be ahead of the game when we actually come to discuss instance variables and the like later.

> Ruby uses a convention to help it distinguish the usage of a name: the first characters of a name indicate how the name is used. Local variables, method parameters, and method names should all start with a lowercase letter or with an underscore. Global variables are prefixed with a dollar sign ($), while instance variables begin with an ``at'' sign (@). Class variables start with two "at" signs (`@@`). Finally, class names, module names, and constants should start with an uppercase letter. Samples of different names are given in Table 2.1 on page 10.

> Following this initial character, a name can be any combination of letters, digits, and underscores (with the proviso that the character following an `@` sign may not be a digit).

`![Screenshot 2024-12-24 at 5.07.23 AM.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/5d3c3854-9cab-6dfc-04c7-83bd079ec5c3.png)`

</details>

#### c. 集合(集合とハッシュ)
|言語|集合|ハッシュ|
|---|---|---|
|Python|リスト|辞書型|
|JS/TS|リスト|オブジェクト|

Pythonにおける辞書、JavaScript/TypeScriptにおけるオブジェクト。いうと、集合はリストで、ハッシュは辞書
配列とハッシュはインデックスが付けられた集合だ。どちらもオブジェクトの集合を格納しており、どんなオブジェクトも、キーを使ってアクセスすることができる。
どちらも、必要に応じてより柔軟性をつけることができる。
配列もハッシュも、(整数、文字列、浮動小数点数など)型を区別するためのオブジェクトを持つことができる。
配列は`[ ]`、ハッシュは`{ }`を使う。


#### d-(i) 配列
配列に関して、キーは整数。
##### 配列を定義する
```ruby
a = [ 1, 'cat', 3.14 ] # リテラル
a = %w{ ant bee cat dog elk } # 省略形
```
##### 配列の任意の要素を出力させる
配列の順番(インデックス)は`0`から始まります。
```ruby
a[0] # 1
```
##### 任意の値を上書きする
```ruby
a[2] = nil
```
##### 配列の中身を出力する
```ruby
a # [1, "cat", nil]
```
##### 空の配列を生成する
```ruby
empty1 = [] # リテラル
empty2 = Array.new # コンストラクタを使用
```
#### d-(ii). ハッシュ
ハッシュはどんなオブジェクトでもキーになりうる。
配列リテラルを使って配列を作ることができる。スクエアブラケット`[ ]`の間の要素の集合。
配列オブジェクトがあれば、インデックスを与えることで個別の要素にアクセスすることができる。
リテラルでは、必ず二つのものを定義する必要がある。**キー**と**値**だ。


##### ハッシュを定義する
```ruby
instSection = {
  'cello'  => 'string',
  'clarinet'  => 'woodwind',
  'drum'  => 'percussion',
  'oboe'  => 'woodwind',
  'trumpet'  => 'brass','violin'  => 'string'
}
```
##### ハッシュのキーを呼び出して、対応する値を表示
```ruby
instSection['oboe'] # "woodwing"
instSection['bassoon'] # 存在しないキーを入力したらnil
```
空のハッシュを生成するとき、`new()`の引数に入れたものが、デフォルトの値になる。
```ruby
histogram = Hash.new(0)
histogram['key1'] # 0
histogram['key1'] = histogram['key1'] + 1
histogram['key1'] # 1
```

<details>
<summary>
本文
</summary>

> Ruby's arrays and hashes are indexed collections. Both store collections of objects, accessible using a key. With arrays, the key is an integer, whereas hashes support any object as a key. Both arrays and hashes grow as needed to hold new elements. It's more efficient to access array elements, but hashes provide more flexibility. Any particular array or hash can hold objects of differing types; you can have an array containing an integer, a string, and a floating point number, as we'll see in a minute.
> You can create and initialize a new array using an array literal---a set of elements between square brackets. Given an array object, you can access individual elements by supplying an index between square brackets, as the next example shows.

```ruby
a = [ 1, 'cat', 3.14 ]   # array with three elements
# access the first element
a[0]	»	1
# set the third element
a[2] = nil
# dump out the array
a	»	[1, "cat", nil]
```
> You can create empty arrays either by using an array literal with no elements or by using the array object's constructor, `Array.new`.

```ruby
empty1 = []
empty2 = Array.new
```

> Sometimes creating arrays of words can be a pain, what with all the quotes and commas. Fortunately, there's a shortcut: `%w`does just what we want.

```ruby
a = %w{ ant bee cat dog elk }
```
|呼び出し||出力|
|---|---|---|
|a[0]|»|"ant"|
|a[3]|»|"dog"|

> Ruby hashes are similar to arrays. A hash literal uses braces rather than square brackets. The literal must supply two objects for every entry: one for the key, the other for the value.
For example, you might want to map musical instruments to their orchestral sections. You could do this with a hash.
```ruby
instSection = {
  'cello'  => 'string',
  'clarinet'  => 'woodwind',
  'drum'  => 'percussion',
  'oboe'  => 'woodwind',
  'trumpet'  => 'brass',
  'violin'  => 'string'
}
```

> Hashes are indexed using the same square bracket notation as arrays.

|呼び出し||出力|
|---|---|---|
|`instSection['oboe']`|»|`"woodwind"`|
|`instSection['cello']`|»|`"string"`|
|`instSection['bassoon']`|»|`nil`|

> As the last example shows, a hash by default returns `nil` when indexed by a key it doesn't contain. Normally this is convenient, as `nil` means `false` when used in conditional expressions. Sometimes you'll want to change this default. For example, if you're using a hash to count the number of times each key occurs, it's convenient to have the default value be zero. This is easily done by specifying a default value when you create a new, empty hash.

```ruby
histogram = Hash.new(0)
```

|呼び出し||出力|
|---|---|---|
|`histogram['key1']`|»|`0`|

```ruby
histogram['key1'] = histogram['key1'] + 1
```

|呼び出し||出力|
|---|---|---|
|`histogram['key1']`|»|`1`|

> Array and hash objects have lots of useful methods: see the discussion starting on page 33, and the reference sections starting on pages 278 and 317, for details.

</details>

---
## 3. Rubyの制御構文

詳細は [ctl.md](../ruby/) を参照。

## 4. 正規表現

詳細は [stx-n-regex.md](../ruby/) を参照。

## 5. ブロックと、ブロックによってできること2つ

詳細は [ctl-block.md](../ruby/) を参照。

## 6. ターミナルにおける入力/出力

### a. 入力
```ruby
gets 
```
`gets`で得た値は、`$_`というグローバル変数に格納される。

### b. 出力
```ruby
puts
print 
printf
```
`print`を引数なしで呼び出すと、`$_`の値が出力される。

<details><summary>本文</summary>

> # Reading and 'Riting
> Ruby comes with a comprehensive I/O library. However, in most of the examples in this book we'll stick to a few simple methods. We've already come across two methods that do output. puts writes each of its arguments, adding a newline after each. print also writes its arguments, but with no newline. Both can be used to write to any I/O object, but by default they write to the console.
Another output method we use a lot is printf, which prints its arguments under the control of a format string (just like printf in C or Perl).
```ruby
printf "Number: %5.2f, String: %s", 1.23, "hello"
```
> produces:
```text
Number:  1.23, String: hello
```
> In this example, the format string "Number: %5.2f, String: %s" tells printf to substitute in a floating point number (allowing five characters in total, with two after the decimal point) and a string.
There are many ways to read input into your program. Probably the most traditional is to use the routine gets, which returns the next line from your program's standard input stream.
```ruby
line = gets
print line
```
> The `gets` routine has a side effect: as well as returning the line just read, it also stores it into the global variable `$_`. This variable is special, in that it is used as the default argument in many circumstances. If you call `print` with no argument, it prints the contents of `$_`. If you write an `if` or `while` statement with just a regular expression as the condition, that expression is matched against `$_`. While viewed by some purists as a rebarbative barbarism, these abbreviations can help you write some concise programs. For example, the following program prints all lines in the input stream that contain the word "Ruby."
```ruby
while gets           # assigns line to $_
  if /Ruby/          # matches against $_
    print            # prints $_
  end
end
```
> The "Ruby way" to write this would be to use an iterator.
```ruby
ARGF.each { |line|  print line  if line =~ /Ruby/ }
```
> This uses the predefined object `ARGF`, which represents the input stream that can be read by a program.

</details>

## 終わり!
最後の一言が書いてあります。
次の章からは**クラス**/**オブジェクト**など、上位概念を扱うようです。

<details>
<summary>本文</summary>

> ## Onward and Upward
> 以上です。いくつかのRubyの基本的機能の爆速紹介を終えました。オブジェクト、メソッド、文字列、コンテナ、正規表現をざっと見てきました。単純な制御構文を眺め、かなりいけてる繰り返し構文も体験しました。願わくは、本章があなたにとって本書の残りが理解するに十分なammunitionを与えたことを望みます。
さあ、次へ進む時です。そしてよりハイレベルな場所へ。次は、クラス、オブジェクトを見ていきます。これまた、Rubyにおいてどちらも最上位の構造体です。 そしてRubyという言語全体において、非常に重要な土台となります。

</details>

---

## Rubyの制御構文

制御構文とは、`if`文や`while`f文など、プログラム全体の全体を決める、**骨組みとなる構造**のことです。

条件分岐も、繰り返しも、ボディではなく`end`を使う。
Perlに似てるらしい。

#### 省略形がある
##### 条件分岐文
**通常の形**
```ruby
if radiation > 3000
  puts "Danger, Will Robinson"
end
```
**省略形**(ブロック内の処理が一行の時)
```ruby
puts "Danger, Will Robinson" if radiation > 3000
```

##### 繰り返し文
**通常の形**
```ruby
while square < 1000
   square = square*square
end
```
**省略形**(ブロック内の処理が一行の時)
```ruby
square = square*square while square < 1000
```

<details>
<summary>
本文
</summary>

> Ruby has all the usual control structures, such as `if` statements and `while` loops. Java, C, and Perl programmers may well get caught by the lack of braces around the bodies of these statements. Instead, Ruby uses the keyword `end` to signify the end of a body.
```ruby
if count > 10
  puts "Try again"
elsif tries == 3
  puts "You lose"
else
  puts "Enter a number"
end
```

> Similarly, `while` statements are terminated with `end`

```ruby
while weight < 100 and numPallets <= 30
  pallet = nextPallet()
  weight += pallet.weight
  numPallets += 1
end
```

> Ruby *statement modifiers* are a useful shortcut if the body of an `if` or `while` statement is just a single expression. Simply write the expression, followed by `if` or `while` and the condition. For example, here's a simple `if` statement.

```ruby
if radiation > 3000
  puts "Danger, Will Robinson"
end
```

> Here it is again, rewritten using a statement modifier.

```ruby
puts "Danger, Will Robinson" if radiation > 3000
```

> Similarly, a `while` loop such as

```ruby
while square < 1000
   square = square*square
end
```

> becomes the more concise

```ruby
square = square*square  while square < 1000
```

> These statement modifiers should seem familiar to Perl programmers.

</details>

---

### ctl conditionalbranch

#### 条件分岐文
##### 通常の形
1. `if`
1. 条件
1. 処理
1. `end`
```ruby
if radiation > 3000
  puts "Danger, Will Robinson"
end
```
##### 省略形(ブロック内の処理が一行の時)
1. 処理(単行)
1. `if`
1. 条件
```ruby
puts "Danger, Will Robinson" if radiation > 3000
```

## ブロックと、ブロックによってできること2つ

### 1. ブロック
#### ブロックの作り方は2通り
* `{ }`で囲む
* `do`と`end`で囲む

### 2. ブロックによってできること
#### メソッドの呼び出しの関連付け
`yield`文を使ってブロックを1回以上呼び出せる。

`yield`を2回呼び出すメソッドを定義
そのメソッドを呼び出す
ブロックを同じ行（メソッドの引数の後）に記述。メソッドの引数の後であって引数ではない！

#### イテレータ
配列などの集合から連続した要素を返すメソッド
```ruby
a = %w( ant bee cat dog elk )    # create an array
a.each { |animal| puts animal }  # iterate over the contents
```

同様に、0回以上関連づいたブロックを呼び出すメソッドを用いることで、CやJavaなどの言語に組み込まれた多くの繰り返し構造体は、Rubyにおいてはメソッド呼び出しでしかない。
```ruby
5.times {  print "*" }
3.upto(6) {|i|  print i }
('a'..'e').each {|char| print char }
```
の結果
```text
*****3456abcde
```

<details><summary>本文</summary>

> This section briefly describes one of Ruby's particular strengths. We're about to look at code blocks: chunks of code that you can associate with method invocations, almost as if they were parameters. This is an incredibly powerful feature. You can use code blocks to implement callbacks (but they're simpler than Java's anonymous inner classes), to pass around chunks of code (but they're more flexible than C's function pointers), and to implement iterators.
Code blocks are just chunks of code between braces or do...end.
```ruby
{ puts "Hello" }       # this is a block

do                     #
  club.enroll(person)  # and so is this
  person.socialize     #
end                    #
```
> Once you've created a block, you can associate it with a call to a method. That method can then invoke the block one or more times using the Ruby `yield` statement. The following example shows this in action. We define a method that calls `yield` twice. We then call it, putting a block on the same line, after the call (and after any arguments to the method).[Some people like to think of the association of a block with a method as a kind of parameter passing. This works on one level, but it isn't really the whole story. You might be better off thinking of the block and the method as coroutines, which transfer control back and forth between themselves.]
```ruby
def callBlock
  yield
  yield
end

callBlock { puts "In the block" }
```
> produces:
```ruby
In the block
In the block
```
> See how the code in the block (`puts "In the block"`) is executed twice, once for each call to yield.
> You can provide parameters to the call to yield: these will be passed to the block. Within the block, you list the names of the arguments to receive these parameters between vertical bars ("`|`").
```ruby
  def callBlock
    yield , 
  end

  callBlock { |, | ... }
```
> Code blocks are used throughout the Ruby library to implement iterators: methods that return successive elements from some kind of collection, such as an array.
```ruby
a = %w( ant bee cat dog elk )    # create an array
a.each { |animal| puts animal }  # iterate over the contents
```
> produces:
```text
ant
bee
cat
dog
elk
```
> Let's look at how we might implement the `Array` class's each iterator that we used in the previous example. The each iterator loops through every element in the array, calling yield for each one. In pseudo code, this might look like:
```ruby
# within class Array...
def each
  for each element
    yield(element)
  end
end
```
> You could then iterate over an array's elements by calling its each method and supplying a block. This block would be called for each element in turn.
```ruby
[ 'cat', 'dog', 'horse' ].each do |animal|
  print animal, " -- "
end
```
> produces:
```text
cat -- dog -- horse --
```
> Similarly, many looping constructs that are built into languages such as C and Java are simply method calls in Ruby, with the methods invoking the associated block zero or more times.
```ruby
5.times {  print "*" }
3.upto(6) {|i|  print i }
('a'..'e').each {|char| print char }
```
> produces:
```text
*****3456abcde
```
> Here we ask the number 5 to call a block five times, then ask the number 3 to call a block, passing in successive values until it reaches 6. Finally, the range of characters from "a" to "e" invokes a block using the method each.

</details>

## ctl thread

Threads and Processes


Ruby gives you two basic ways to organize your program so that you can run different parts of it ``at the same time.'' You can split up cooperating tasks within the program, using multiple threads, or you can split up tasks between different programs, using multiple processes. Let's look at each in turn.


### マルチスレッド


2つのことを同時に行う最も簡単な方法は、Rubyのスレッドを使用することです。
これらは完全にプロセス内で実装され、Rubyインタプリタ内で動作します。
これにより、Rubyスレッドは完全に移植可能で、オペレーティングシステムには依存しませんが、ネイティブスレッドを使用することで得られる特定の利点は得られません。
スレッド飢餓（低優先度のスレッドが実行されない）を経験する可能性があります。
また、スレッドがデッドロック状態になると、プロセス全体が停止することがあります。
もしスレッドが長時間かかるオペレーティングシステムへの呼び出しを行うと、すべてのスレッドが停止し、インタプリタが制御を取り戻すまで他のスレッドは停止します。
ただし、これらの潜在的な問題に不安を感じても、Rubyスレッドはコードの並列処理を実現するための軽量で効率的な方法です。


#### Rubyスレッドの作成


新しいスレッドの作成は非常に簡単です。次のコード断片は、Webページのセットを並列でダウンロードするものです。各リクエストに対して、コードはHTTPトランザクションを処理するための個別のスレッドを作成します。


```ruby
require 'net/http'

pages = %w(
  www.rubycentral.com
  www.awl.com
  www.pragmaticprogrammer.com
)

threads = []

for page in pages
  threads << Thread.new(page) { |myPage|
    h = Net::HTTP.new(myPage, 80)
    puts "Fetching: #{myPage}"
    resp, data = h.get('/', nil)
    puts "Got #{myPage}:  #{resp.message}"
  }
end

threads.each { |aThread| aThread.join }
```


結果は次のようになります：


```vb.net
Fetching: www.rubycentral.com
Fetching: www.awl.com
Fetching: www.pragmaticprogrammer.com
Got www.rubycentral.com:  OK
Got www.pragmaticprogrammer.com:  OK
Got www.awl.com:  OK
```


このコードを詳細に見てみましょう。新しいスレッドは`Thread.new`を使って作成され、その中で実行されるコードがブロックとして渡されます。今回のケースでは、`net/http`ライブラリを使用して、指定されたサイトのトップページを取得しています。このトレースから、これらのフェッチが並列で行われていることがわかります。


スレッドを作成するとき、必要なHTMLページをパラメータとして渡します。このパラメータは`myPage`としてブロックに渡されます。なぜ、単に`page`という変数の値をブロック内で使うのではなく、`myPage`という名前を使っているのでしょうか？スレッドは、スレッドが開始された時点で存在しているすべてのグローバル変数、インスタンス変数、ローカル変数を共有します。兄弟がいる人ならわかるように、共有が必ずしも良いことばかりではないのです。この場合、3つのスレッドすべてが`page`という変数を共有します。最初のスレッドが開始され、`page`は`http://www.rubycentral.com`に設定されます。その間にスレッドを作成するループは続いています。2回目では、`page`が`http://www.awl.com`に設定されます。もし最初のスレッドがまだ`page`変数を使い終わっていなければ、新しい値が使われてしまうことになります。このようなバグは追跡が難しいです。しかし、スレッドブロック内で作成されたローカル変数は、そのスレッド専用のローカル変数であり、各スレッドが独自のコピーを持ちます。今回の場合、`myPage`変数はスレッドが作成された時に設定され、各スレッドは独自のページアドレスのコピーを持つことになります。


#### スレッドの操作


プログラムの最後の行で発生するもう一つの微妙な点があります。なぜ、作成した各スレッドで`join`を呼び出しているのでしょうか？Rubyプログラムが終了すると、すべての実行中のスレッドは終了しますが、特定のスレッドが終了するのを待つためには、そのスレッドの`Thread#join`メソッドを呼び出すことができます。呼び出し元のスレッドは、指定されたスレッドが終了するまでブロックされます。各リクエストスレッドで`join`を呼ぶことで、メインプログラムが終了する前に、すべてのリクエストが完了することを確認できます。


`join`に加えて、スレッドを操作するための便利なルーチンがいくつかあります。まず、現在のスレッドには常に`Thread.current`を使ってアクセスできます。また、`Thread.list`を使用すると、実行可能または停止したすべてのスレッドのリストを取得できます。特定のスレッドの状態を確認するには、`Thread#status`や`Thread#alive?`を使います。さらに、`Thread#priority=`を使用して、スレッドの優先度を調整することができます。優先度の高いスレッドは、低いスレッドよりも先に実行されます。


#### スレッド変数


前のセクションで説明したように、スレッドは作成時にスコープ内にある変数には通常アクセスできますが、スレッドブロック内で作成されたローカル変数はそのスレッド専用です。しかし、他のスレッド（メインスレッドも含む）からアクセスできるスレッド専用の変数が必要な場合もあります。その場合、スレッドにはスレッドローカル変数を作成し、名前でアクセスする特別な機能があります。スレッドオブジェクトを`Hash`のように扱い、`[]=`で要素を書き込み、`[]`で読み取ります。次の例では、各スレッドがスレッドローカル変数`mycount`を使って、`count`変数の現在の値を記録します（このコードには競合状態がありますが、同期についてはまだ説明していないので、今は無視します）。


```ruby
count = 0
arr = []

10.times do |i|
  arr[i] = Thread.new {
    sleep(rand(0)/10.0)
    Thread.current["mycount"] = count
    count = 1
  }
end

arr.each {|t| t.join; print t["mycount"], ", "}
puts "count = #{count}"
```


結果は次の通りです：


```vb.net
8, 0, 3, 7, 2, 1, 6, 5, 4, 9, count = 10
```


メインスレッドはサブスレッドの終了を待ち、その後、各スレッドが記録した`count`の値を出力します。興味を引くために、各スレッドは値を記録する前にランダムな時間を待機します。


#### スレッドと例外


もしスレッドが処理されていない例外を発生させた場合、どうなるのでしょうか？それは`abort_on_exception`フラグの設定に依存します。`abort_on_exception`が`false`（デフォルト）であれば、処理されていない例外は現在のスレッドを終了させ、他のスレッドはそのまま実行され続けます。以下の例では、スレッド3が失敗して出力を生成しませんが、他のスレッドのトレースは表示されます。


```ruby
threads = []
6.times { |i|
  threads << Thread.new(i) {
    raise "Boom!" if i == 3
    puts i
  }
}
threads.each {|t| t.join }
```


結果は次の通りです：


```ruby
01 2
prog.rb:4: Boom! (RuntimeError)
  from prog.rb:8:in `join'
  from prog.rb:8
  from prog.rb:8:in `each'
  from prog.rb:8
```


しかし、`abort_on_exception`を`true`に設定すると、未処理の例外が発生するとすべてのスレッドが終了します。スレッド3が終了した時点で、もう出力は生成されません。


```ruby
Thread.abort_on_exception = true
threads = []
6.times { |i|
  threads << Thread.new(i) {
    raise "Boom!" if i == 3
    puts i
  }
}
threads.each {|t| t.join }
```


結果は次の通りです：


```ruby
01 2
prog.rb:5: Boom! (RuntimeError)
  from prog.rb:7:in `initialize'
  from prog.rb:7:in `new'
  from prog.rb:7
  from prog.rb:3:in `times'
  from prog.rb:3
```


### Controlling the Thread Scheduler


In a well-designed application, you'll normally just let threads do their thing; building timing dependencies into a multithreaded application is generally considered to be bad form.
However, there are times when you need to control threads. Perhaps the jukebox has a thread that displays a light show. We might need to stop it temporarily when the music stops. You might have two threads in a classic producer-consumer relationship, where the consumer has to pause if the producer gets backlogged.
Class Thread provides a number of methods to control the thread scheduler. Invoking Thread.stop stops the current thread, while Thread#run arranges for a particular thread to be run. Thread.pass deschedules the current thread, allowing others to run, and Thread#join and Thread#value suspend the calling thread until a given thread finishes.
We can demonstrate these features in the following, totally pointless program.


```ruby
t = Thread.new { sleep .1; Thread.pass; Thread.stop; }
t.status	»	"sleep"
t.run
t.status	»	"run"
t.run
t.status	»	false
```


However, using these primitives to achieve any kind of real synchronization is, at best, hit or miss; there will always be race conditions waiting to bite you. And when you're working with shared data, race conditions pretty much guarantee long and frustrating debugging sessions. Fortunately, threads have one additional facility---the idea of a critical section. Using this, we can build a number of secure synchronization schemes.


### Mutual Exclusion


The lowest-level method of blocking other threads from running uses a global ``thread critical'' condition. When the condition is set to true (using the Thread.critical= method), the scheduler will not schedule any existing thread to run. However, this does not block new threads from being created and run. Certain thread operations (such as stopping or killing a thread, sleeping in the current thread, or raising an exception) may cause a thread to be scheduled even when in a critical section.
Using Thread.critical= directly is certainly possible, but it isn't terribly convenient. Fortunately, Ruby comes packaged with several alternatives. Of these, two of the best, class Mutex and class ConditionVariable, are available in the thread library module; see the documentation beginning on page 457.


#### The Mutex Class


Mutex is a class that implements a simple semaphore lock for mutually exclusive access to some shared resource. That is, only one thread may hold the lock at a given time. Other threads may choose to wait in line for the lock to become available, or may simply choose to get an immediate error indicating that the lock is not available.
A mutex is often used when updates to shared data need to be atomic. Say we need to update two variables as part of a transaction. We can simulate this in a trivial program by incrementing some counters. The updates are supposed to be atomic---the outside world should never see the counters with different values. Without any kind of mutex control, this just doesn't work.


```ruby
count1 = count2 = 0
difference = 0
counter = Thread.new do
  loop do
    count1 += 1
    count2 += 1
  end
end
spy = Thread.new do
  loop do
    difference += (count1 - count2).abs
  end
end
sleep 1
Thread.critical = 1
count1	»	184846
count2	»	184846
difference	»	58126
```


This example shows that the ``spy'' thread woke up a large number of times and found the values of count1 and count2 inconsistent.
Fortunately we can fix this using a mutex.


```ruby
require 'thread'
mutex = Mutex.new

count1 = count2 = 0
difference = 0
counter = Thread.new do
  loop do
    mutex.synchronize do
      count1 += 1
      count2 += 1
    end
  end
end
spy = Thread.new do
  loop do
    mutex.synchronize do
      difference += (count1 - count2).abs
    end
  end
end
```


```vb.net
sleep 1
mutex.lock
count1	»	21192
count2	»	21192
difference	»	0
```


By placing all accesses to the shared data under control of a mutex, we ensure consistency. Unfortunately, as you can see from the numbers, we also suffer quite a performance penalty.


#### Condition Variables


Using a mutex to protect critical data is sometimes not enough. Suppose you are in a critical section, but you need to wait for some particular resource. If your thread goes to sleep waiting for this resource, it is possible that no other thread will be able to release the resource because it cannot enter the critical section---the original process still has it locked. You need to be able to give up temporarily your exclusive use of the critical region and simultaneously tell people that you're waiting for a resource. When the resource becomes available, you need to be able to grab it and reobtain the lock on the critical region, all in one step.
This is where condition variables come in. A condition variable is simply a semaphore that is associated with a resource and is used within the protection of a particular mutex. When you need a resource that's unavailable, you wait on a condition variable. That action releases the lock on the corresponding mutex. When some other thread signals that the resource is available, the original thread comes off the wait and simultaneously regains the lock on the critical region.


```ruby
require 'thread'
mutex = Mutex.new
cv = ConditionVariable.new

a = Thread.new {
  mutex.synchronize {
    puts "A: I have critical section, but will wait for cv"
    cv.wait(mutex)
    puts "A: I have critical section again! I rule!"
  }
}

puts "(Later, back at the ranch...)"

b = Thread.new {
  mutex.synchronize {
    puts "B: Now I am critical, but am done with cv"
    cv.signal
    puts "B: I am still critical, finishing up"
  }
}
a.join
b.join
```


produces:


```vb.net
A: I have critical section, but will wait for cv(Later, back at the ranch...)

B: Now I am critical, but am done with cv
B: I am still critical, finishing up
A: I have critical section again! I rule!
```


For alternative implementations of synchronization mechanisms, see monitor.rb and sync.rb in the lib subdirectory of the distribution.


### Running Multiple Processes


Sometimes you may want to split a task into several process-sized chunks---or perhaps you need to run a separate process that was not written in Ruby. Not a problem: Ruby has a number of methods by which you may spawn and manage separate processes.


#### Spawning New Processes


There are several ways to spawn a separate process; the easiest is to run some command and wait for it to complete. You might find yourself doing this to run some separate command or retrieve data from the host system. Ruby does this for you with the system and backquote methods.


```ruby
system("tar xzf test.tgz")	»	tar: test.tgz: Cannot open: No such file or directory\ntar: Error is not recoverable: exiting now\ntar: Child returned status 2\ntar: Error exit delayed from previous errors\nfalse
result = `date`
result	»	"Sun Jun  9 00:08:50 CDT 2002\n"
```


The method Kernel::system executes the given command in a subprocess; it returns true if the command was found and executed properly, false otherwise. In case of failure, you'll find the subprocess's exit code in the global variable $?.
One problem with system is that the command's output will simply go to the same destination as your program's output, which may not be what you want. To capture the standard output of a subprocess, you can use the backquotes, as with `date` in the previous example. Remember that you may need to use String#chomp to remove the line-ending characters from the result.
Okay, this is fine for simple cases---we can run some other process and get the return status. But many times we need a bit more control than that. We'd like to carry on a conversation with the subprocess, possibly sending it data and possibly getting some back. The method IO.popen does just this. The popen method runs a command as a subprocess and connects that subprocess's standard input and standard output to a Ruby IO object. Write to the IO object, and the subprocess can read it on standard input. Whatever the subprocess writes is available in the Ruby program by reading from the IO object.
For example, on our systems one of the more useful utilities is pig, a program that reads words from standard input and prints them in pig Latin (or igpay atinlay). We can use this when our Ruby programs need to send us output that our 5-year-olds shouldn't be able to understand.
pig = IO.popen("pig", "w+")
pig.puts "ice cream after they go to bed"
pig.close_write
puts pig.gets
produces:
iceway eamcray afterway eythay ogay otay edbay
This example illustrates both the apparent simplicity and the real-world complexities involved in driving subprocesses through pipes. The code certainly looks simple enough: open the pipe, write a phrase, and read back the response. But it turns out that the pig program doesn't flush the output it writes. Our original attempt at this example, which had a pig.puts followed by a pig.gets, hung forever. The pig program processed our input, but its response was never written to the pipe. We had to insert the pig.close_write line. This sends an end-of-file to pig's standard input, and the output we're looking for gets flushed as pig terminates.
There's one more twist to popen. If the command you pass it is a single minus sign (``--''), popen will fork a new Ruby interpreter. Both this and the original interpreter will continue running by returning from the popen. The original process will receive an IO object back, while the child will receive nil.


```ruby
pipe = IO.popen("-","w+")
if pipe
  pipe.puts "Get a job!"
  $stderr.puts "Child says '#{pipe.gets.chomp}'"
else
  $stderr.puts "Dad says '#{gets.chomp}'"
  puts "OK"
end
```


produces:


```vb.net
Dad says 'Get a job!'
Child says 'OK'
```s
In addition to popen, the traditional Unix calls Kernel::fork , Kernel::exec , and IO.pipe are available on platforms that support them. The file-naming convention of many IO methods and Kernel::open will also spawn subprocesses if you put a ``|'' as the first character of the filename (see the introduction to class IO on page 325 for details). Note that you cannot create pipes using File.new ; it's just for files.
#### Independent Children
Sometimes we don't need to be quite so hands-on: we'd like to give the subprocess its assignment and then go on about our business. Some time later, we'll check in with it to see if it has finished. For instance, we might want to kick off a long-running external sort.
```ruby
exec("sort testfile > output.txt") if fork == nil
# The sort is now running in a child process
# carry on processing in the main program

# then wait for the sort to finish
Process.wait
```


The call to Kernel::fork returns a process id in the parent, and nil in the child, so the child process will perform the Kernel::exec call and run sort. Sometime later, we issue a Process::wait call, which waits for the sort to complete (and returns its process id).
If you'd rather be notified when a child exits (instead of just waiting around), you can set up a signal handler using Kernel::trap (described on page 427). Here we set up a trap on `SIGCLD`, which is the signal sent on "death of child process."


```ruby
trap("CLD") {
  pid = Process.wait
  puts "Child pid #{pid}: terminated"
  exit
}

exec("sort testfile > output.txt") if fork == nil

# do other stuff...
```


produces:


```vb.net
Child pid 31842: terminated
```


#### Blocks and Subprocesses


IO.popen works with a block in pretty much the same way as File.open does. Pass popen a command, such as date, and the block will be passed an IO object as a parameter.


```ruby
IO.popen ("date") { |f| puts "Date is #{f.gets}" }
```


produces:


```vb.net
Date is Sun Jun  9 00:08:50 CDT 2002
```


The IO object will be closed automatically when the code block exits, just as it is with File.open .
If you associate a block with Kernel::fork , the code in the block will be run in a Ruby subprocess, and the parent will continue after the block.


```ruby
fork do
  puts "In child, pid = #$$"
  exit 99
end
pid = Process.wait
puts "Child terminated, pid = #{pid}, exit code = #{$? >> 8}"
```


produces:


```vb.net
In child, pid = 31849
Child terminated, pid = 31849, exit code = 99
```


One last thing. Why do we shift the exit code in $? 8 bits to the right before displaying it? This is a ``feature'' of Posix systems: the bottom 8 bits of an exit code contain the reason the program terminated, while the higher-order 8 bits hold the actual exit code.

## otg-naming

`![Screenshot 2024-12-24 at 5.07.23 AM.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/5d3c3854-9cab-6dfc-04c7-83bd079ec5c3.png)`
#### b-(ii). 名前
名前の最初の文字はその名前の使われ方を表す。

`@`の後に数字はこれません！

##### 小文字か`_`で始まる
1. **ローカル変数**(`name`, `fishAndChips`, `x_axis`, `thx1138`, `_26`)
1. **メソッドの引数**
1. **メソッドの名前**
##### `$`で始まる
**グローバル変数**(`$debug`, `$CUSTOMER`, `$_`, `$plan9`, `$Global`)
##### `@`で始まる
**インスタンス変数**(`@name`, `@point_1`, `@X`, `@_`, `@plan9`)
##### `@@`で始まる
**クラス変数**(`@@total`, `@@symtab`, `@@N`, `@@x_pos`, `@@SINGLE`)
##### 大文字で始まる
**クラス名**(`PI`, `FeetPerMile`, `String`, `MyClass`, `Jazz_Song`)
**モジュール名**
**定数**

### otg notation

#### 書法
Rubyの書法はとてもシンプルです。
1. 文末にセミコロンはいりません。
1. `#`でコメントアウトができます。
1. インデントに関する制約はありません。

## stx-n-number

### 数字型
Ruby supports integers and floating-point numbers. This section covers how integers are handled, their types, representations, and special features.

#### 1. 整数型
FixnumとBignumの交換は自動的に行われる
##### Fixnum

* $-2^{30}$ to $2^{30}-1$ か $-2^{62}$ to $2^{62}-1$
* もちろんだがバイナリで保存される
```ruby
num = 8
7.times do
  print num.class, " ", num, "\n"
  num *= num
end
```
Output:
```textss
Fixnum 8
Fixnum 64
Fixnum 4096
Fixnum 16777216
Bignum 281474976710656
Bignum 79228162514264337593543950336
Bignum 6277101735386680763835789423207666416102355444464034512896
```
#### Bignum
Fixnumの範囲を超えるデータ量の数字は自動的にBignumに割り当てられる
小さな整数の可変長集合として実行される．

#### 2. 整数表示
Base Indicators

Ruby supports decimal, hexadecimal, octal, and binary formats for integers.
Examples:
ruby
Copy code
123456                    # Decimal Fixnum
123_456                   # Decimal Fixnum (underscore ignored)
-543                      # Negative Fixnum
123_456_789_123_345_789   # Large number (Bignum)
0xaabb                    # Hexadecimal
0377                      # Octal
-0b101_010                # Binary (negated)
Underscore in Numbers

Underscores can be used to improve readability in large numbers.
Ignored in interpretation.
ASCII Character and Escape Sequences

You can use a ? prefix to get the integer value corresponding to an ASCII character or escape sequence.
Examples:
ruby
Copy code
?A          # 65
?\n         # 10 (newline character)
Control and Meta Combinations

Control and meta key combinations can be generated using the following syntax:
ruby
Copy code
?\C-x       # Control-x
?\M-x       # Meta-x
?\M-\C-x    # Meta-Control-x

## 正規表現

正規表現とは、文字列を検索したり条件文にする時に、詳細な条件をつけられるものです。

<details>
<summary>
冒頭でのお気持ち表明
</summary>

Perl, Python, awkなどのスクリプト言語などにしかなく、著者はそれを*恥ずべきことだ*と言っている。
テキスト処理をするのに非常に優れたツールであり、
それだけで本がまるまる一冊かけてしまう(cf. "*Mastering Regular Expressions*")くらいに、正規表現は奥深い。
ここでは深入りできないが、エッセンスを詰め込むつもりだ。詳細まで含めたものはこの本の後で設けるらしい。

</details>

* パターンを`/`と`/`の間に挟んだらよい。
* Rubyにおいては、正規表現もオブジェクトのひとつ。

<br><br>

**どれかの文字列に一致する**
```ruby
/Perl|Python/
```

**`( )`で区切る**
```ruby
/P(erl|ython)/
```

**繰り返し**
```ruby
/ab+c/
```

**0回以上繰り返す**
```ruby
/ab*c/
```

#### 文字クラス
**ホワイトスペース(`Space`, `tab`, 改行など…)に対応**
```ruby
/\s/
```
**数字に対応する**
```ruby
/\d/
```
**典型的な言葉に出現しうる文字と対応する**
```ruby
/\w/
```
##### 任意一文字に対応
```ruby
/./
```

"`=~`"
If the pattern is found in the string, `=~`
1. returns its starting position
1. returns `nil`
`if`や`while`などの制御構文での条件でも使うことができるよ。
```ruby
if line =~ /Perl|Python/
  puts "Scripting language mentioned: #{line}"
end
```

正規表現で一致した文字列の部分は置換メソッドでテキストに変えられる。
```ruby
line.sub(/Perl/, 'Ruby') # replace first 'Perl' with 'Ruby'
line.gsub(/Python/, 'Ruby') # replace every 'Python' with 'Ruby'
```

<details>

<summary>
本文
</summary>

> ## Regular Expressions
> Most of Ruby's built-in types will be familiar to all programmers. A majority of languages have strings, integers, floats, arrays, and so on. However, until Ruby came along, regular expression support was generally built into only the so-called scripting languages, such as Perl, Python, and awk. This is a shame: regular expressions, although cryptic, are a powerful tool for working with text.
Entire books have been written about regular expressions (for example, *Mastering Regular Expressions*), so we won't try to cover everything in just a short section. Instead, we'll look at just a few examples of regular expressions in action. You'll find full coverage of regular expressions starting on page 56.
A regular expression is simply a way of specifying a *pattern* of characters to be matched in a string. In Ruby, you typically create a regular expression by writing a pattern between slash characters (/*pattern*/). And, Ruby being Ruby, regular expressions are of course objects and can be manipulated as such.

> For example, you could write a pattern that matches a string containing the text "Perl" or the text "Python" using the following regular expression.

```ruby
/Perl|Python/
```

> The forward slashes delimit the pattern, which consists of the two things we're matching, separated by a pipe character ("`|`"). You can use parentheses within patterns, just as you can in arithmetic expressions, so you could also have written this pattern as `/P(erl|ython)/`
You can also specify repetition within patterns. `/ab+c/` matches a string containing an "`a`" followed by one or more "`b`"s, followed by a "`c`". Change the plus to an asterisk, and `/ab*c/` creates a regular expression that matches an "a", zero or more "b"s, and a "c".
You can also match one of a group of characters within a pattern. Some common examples are character classes such as "`\s`", which matches a whitespace character (space, tab, newline, and so on), "`\d`", which matches any digit, and "`\w`", which matches any character that may appear in a typical word. The single character "." (a period) matches any character.

We can put all this together to produce some useful regular expressions.

```ruby
/\d\d:\d\d:\d\d/     # a time such as 12:34:56
/Perl.*Python/       # Perl, zero or more other chars, then Python
/Perl\s+Python/      # Perl, one or more spaces, then Python
/Ruby (Perl|Python)/ # Ruby, a space, and either Perl or Python
```

> Once you have created a pattern, it seems a shame not to use it. The match operator "`=~`" can be used to match a string against a regular expression. If the pattern is found in the string, `=~` returns its starting position, otherwise it returns `nil`. This means you can use regular expressions as the condition in `if` and `while` statements. For example, the following code fragment writes a message if a string contains the text 'Perl' or 'Python'.
```ruby
if line =~ /Perl|Python/
  puts "Scripting language mentioned: #{line}"
end
```

> The part of a string matched by a regular expression can also be replaced with different text using one of Ruby's substitution methods.

```ruby
line.sub(/Perl/, 'Ruby') # replace first 'Perl' with 'Ruby'
line.gsub(/Python/, 'Ruby') # replace every 'Python' with 'Ruby'
```

> We'll have a lot more to say about regular expressions as we go through the book.

</details>

---

## stx-n-string

### リテラル
以下の記号で文字列を囲めば、文字列としてコンピュータが理解できる。
ただ、シングルクォーテーションを使ったときの方がCPUの処理が速くなる。
ダブルクォーテーションの場合は、中に`\`で始まる制御文字を許可するので、そっちを探すため、遅くなる。

#### シングルクォーテーション(`'`)
#### ダブルクォーテーション(`"`)

#### リテラル
1. シングルクォーテーション(`'`)
1. ダブルクォーテーション(`"`)

以上で文字列を囲めば、文字列としてコンピュータが理解できる。
ただ、シングルクォーテーションを使ったときの方がCPUの処理が速くなる。
ダブルクォーテーションの場合は、中に`\`で始まる制御文字を許可するので、そっちを探すため、遅くなる。

Simple, with minimal escape sequences:
```ruby　
'\\' # Escaped backslash
'\'' # Escaped apostrophe
```
becomes
```text
\
'
```

```ruby
'escape using "\\"'   # => escape using "\"
'That\'s right'       # => That's right
Double-Quoted Strings ("):
```
Supports more escape sequences, such as \n (newline).
Allows interpolation of Ruby expressions using #{}.
Examples:

```ruby
"Seconds/day: #{24*60*60}"   # => Seconds/day: 86400
"#{'Ho! '*3}Merry Christmas" # => Ho! Ho! Ho! Merry Christmas
"This is line #$."           # => This is line 3
Escape Sequences in Double-Quoted Strings
Refer to Table 18.2 (Page 203) for a complete list of escape sequences.
```

##### Advanced String Construction
`%q` and `%Q` Literals:

`%q`: Single-quoted string (no interpolation or special escape sequences).
`%Q`: Double-quoted string (supports interpolation and escape sequences).
Examples:

```ruby
%q/general single-quoted string/   # => general single-quoted string
%Q!general double-quoted string!  # => general double-quoted string
%Q{Seconds/day: #{24*60*60}}      # => Seconds/day: 86400
The character following q or Q acts as a delimiter. If it is an opening symbol (e.g., {, [, (, <), the string ends at the matching closing symbol.
```

Here Documents (<<):

Creates multi-line strings using a special syntax:

ruby
Copy code
aString = <<END_OF_STRING
The body of the string
is the input lines up to
one ending with the same
text that followed the '<<'
END_OF_STRING
By default, the terminator must start in the first column. You can indent it by adding a - after the <<.

Examples:

```ruby
Copy code
print <<-STRING1, <<-STRING2
   Concat
STRING1
      enate
STRING2
# Produces:
# Concat
# enate
```


Here’s an organized version of the text, dividing it into sections for better readability and flow: 

## stx-oop

1. クラス自体をどのように定義するか
2. インスタンスの作り方
3. インスタンス自体

### 1. 導入
<!-- これまでの例を見て、Rubyがオブジェクト指向言語だという主張について疑問に思っているかもしれません。さて、この章ではその主張をどのように証明するかについて説明します。Rubyでクラスとオブジェクトを作成する方法や、Rubyが多くのオブジェクト指向言語よりも強力である点について見ていきます。その過程で、次の億ドル製品「インターネット対応ジャズ＆ブルーグラスジュークボックス」の一部を実装していきます。 -->

<!-- 数ヶ月にわたる作業の結果、我々の高給取りの研究開発チームは、ジュークボックスには曲が必要だと結論しました。そこで、まずは「曲」を表すRubyのクラスを作成するのが良い考えだとわかりました。実際の曲には名前、アーティスト、再生時間があるので、プログラム内の曲オブジェクトにもそれらを持たせる必要があります。 -->

まずは基本的なクラスSongを作成し、単一のメソッドinitializeだけを含めてみます。
```ruby
class Song
  def initialize(name, artist, duration)
    @name     = name
    @artist   = artist
    @duration = duration
  end
end
```
`initialize`はRubyプログラムで特別なメソッドです。
1. Song.newを呼び出して新しいSongオブジェクトを作成
2. Rubyは初期化されていないオブジェクトを作成
3. そのオブジェクトの`initialize`メソッドを呼び出し
4. `new`に渡された引数がinitializeメソッドに渡されます。

これにより、オブジェクト(インスタンス)の状態(ステート, 変数などのこと)を設定するためのコードを書くことができます。

<!-- Songクラスの場合、`initializ`eメソッドは3つのパラメータを受け取ります。 -->

`.new()`の引数はメソッド内でローカル変数のように扱われ、ローカル変数の命名規則(小文字で始まる)に従う

各オブジェクトはそれぞれ独自の曲を表しているので、Songオブジェクトごとに名前、アーティスト、再生時間を保持する必要があります。これには、オブジェクト内でインスタンス変数としてこれらの値を保存します。Rubyではインスタンス変数は名前の前に「@」を付けるだけで表現できます。
<!-- 例えば、パラメータnameはインスタンス変数@nameに、artistは@artistに、durationは@durationにそれぞれ割り当てられます。 -->

<!-- では、この新しいクラスをテストしてみましょう。 -->
クラスの中身を見る方法
```ruby
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.inspect  # => "#<Song:0x401b4924 @duration=260, @artist=\"Fleck\", @name=\"Bicylops\">"
```

<!-- うまくいったようです。 -->
デフォルトで、`inspect`メッセージは任意のオブジェクトに送信でき, オブジェクトのIDとインスタンス変数が表示されます。
インスタンス変数が正しく設定されていることがわかります。

私たちの経験から、開発中にSongオブジェクトの内容を何度も印刷することになるでしょうが、inspectのデフォルトフォーマットはあまり便利ではありません。
幸い、Rubyにはすべてのオブジェクトに対して文字列として表示される`to_s`という標準メソッドがあります。これを曲に試してみましょう。
```ruby
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.to_s  # => "#<Song:0x401b499c>"
```
あまり役に立ちませんでしたね—オブジェクトIDだけが表示されました。

そこで、`to_s`メソッドをクラス内でオーバーライドしてみましょう。この機会に、私たちがこの本でどのようにクラス定義を示しているかについても触れておきましょう。

Rubyでは、クラスは決して閉じられることはありません。既存のクラスに新しいメソッドを追加することができます

これには、自分で作成したクラスだけでなく、標準の組み込みクラスも含まれます。

既存のクラス定義を開くことで、新しい内容がそのクラスに追加されます。

これは私たちにとって非常に便利です。この章を通して、クラスに機能を追加していく過程で、新しいメソッドだけをクラス定義として示し、古いものはそのままにしておきます。これにより、各例で冗長なコードを繰り返す必要がなくなります。もちろん、もしこのコードを最初から作成するのであれば、すべてのメソッドを一つのクラス定義内に書くことになるでしょう。

さて、詳細はここまでにして、Songクラスにto_sメソッドを追加しましょう。
```ruby
class Song
  def to_s
    "Song: #{@name}--#{@artist} (#{@duration})"
  end
end

aSong = Song.new("Bicylops", "Fleck", 260)
aSong.to_s  # => "Song: Bicylops--Fleck (260)"
```
素晴らしい、進展があります。

<!-- しかし、ここで少し微妙な点を見落としました。 -->

<!-- Rubyがすべてのオブジェクトにto_sをサポートしていると述べましたが、その仕組みについては説明していませんでした。 -->
その答えは、継承、サブクラス化、そしてRubyがオブジェクトにメッセージを送る際にどのメソッドを実行するかをどのように決定するかに関係しています。
<!-- これは次のセクションで扱う内容です。 -->

### 2. 継承とメッセージ
継承を使うと、別のクラスを基にして、新しいクラスを作成することができます。
<!-- 例えば、私たちのジュークボックスには「曲」という概念があり、これをSongクラスで表現しています。 -->
<!-- そこにマーケティング担当者がやってきて、カラオケ機能を追加するように言われました。 -->
<!-- カラオケの曲は、他の曲とほとんどp同じですが（歌声は入っていませんが、それは問題ではありません）、歌詞とタイミング情報を持っています。 -->
<!-- ジュークボックスがカラオケ曲を再生するとき、歌詞は曲の進行に合わせてジュークボックスの画面に流れる必要があります。 -->
<!-- この問題に対処するためには、新しいクラスKaraokeSongを定義します。KaraokeSongはSongとほとんど同じですが、歌詞トラックを追加します。 -->
`Song`クラスから派生して`KaraokeSong`というサブクラスを作る例
```ruby
class KaraokeSong < Song
  def initialize(name, artist, duration, lyrics)
    super(name, artist, duration)
    @lyrics = lyrics
  end
end
```
`< Song`というクラス定義の行は、KaraokeSongがSongのサブクラスであることをRubyに伝えます。（予想通り、これによりSongはKaraokeSongの親クラスになります。人々はこれを親子関係と呼ぶこともあります。）
今のところ、`initialize`メソッドについては心配しないでください。`super`の使い方については後で説明します。

それでは、`KaraokeSong`を作成して、コードが動作するか確認してみましょう。（最終システムでは、歌詞はテキストとタイミング情報を含むオブジェクトに格納されますが、ここでは単に文字列を使ってテストします。これは型がない言語のもう一つの利点です---コードを実行し始める前にすべてを定義する必要はありません。）
```ruby
aSong = KaraokeSong.new("My Way", "Sinatra", 225, "And now, the...")
aSong.to_s  # => "Song: My Way--Sinatra (225)"
```
実行はできましたが、なぜ`to_s`メソッドに歌詞が表示されないのでしょうか？
Rubyが
メッセージがオブジェクトに送られたときに、どのメソッドを呼び出すべきかをどのように決定するかに関係しています。
Rubyが`aSong.to_s`というメソッド呼び出しをコンパイルするとき、実際にはto_sメソッドがどこにあるかはわかりません。そのため、プログラムが実行されるまで決定を遅延させます。そのとき、RubyはaSongのクラスを見て、そのクラスがメッセージと同じ名前のメソッドを実装していれば、そのメソッドを実行します。もし見つからなければ、Rubyは親クラス、さらに親クラスを遡って探します。もし適切なメソッドが見つからなければ、特別な処理が行われ、通常はエラーが発生します。

では、私たちの例に戻りましょう。to_sメソッドをaSongというKaraokeSongクラスのオブジェクトに送ったところ、RubyはKaraokeSongクラス内でto_sメソッドを見つけられませんでした。そのため、RubyはKaraokeSongの親であるSongクラスを調べ、そこに私たちがページ18で定義したto_sメソッドを見つけたのです。だから、歌詞が表示されないのです。Songクラスは歌詞について何も知りません。
```ruby
class KaraokeSong
  # ...
  def to_s
    "KS: #{@name}--#{@artist} (#{@duration}) [#{@lyrics}]"
  end
end
```
再度テストしてみましょう。
```ruby
aSong = KaraokeSong.new("My Way", "Sinatra", 225, "And now, the...")
aSong.to_s  # => "KS: My Way--Sinatra (225) [And now, the...]"
```
これで、@lyricsインスタンス変数の値が正しく表示されるようになりました。しかし、この実装には問題があります。なぜなら、親クラスの内部状態に直接アクセスしているからです。これにより、親クラスの実装に強く依存することになります。例えば、もしSongクラスを変更して曲の長さをミリ秒単位で保存するようにした場合、KaraokeSongは突飛な値を表示することになってしまいます。たとえば、「『My Way』のカラオケバージョンが3750分も続く」というのはあまりにも怖すぎます。

この問題を回避するために、各クラスは自分の内部状態を管理します。KaraokeSong#to_sが呼ばれると、まず親のto_sメソッドを呼び出して曲の詳細を取得し、それに歌詞情報を追加して結果を返すようにします。ここで使うのがRubyのsuperキーワードです。superを引数なしで呼び出すと、Rubyは現在のオブジェクトの親にメッセージを送り、親の同名のメソッドを呼び出します。その際、現在のメソッドに渡された引数も親に渡されます。

それでは、新しいto_sメソッドを実装してみましょう。
```ruby
class KaraokeSong < Song
  # 自分を文字列としてフォーマットするために
  # 親の#to_sの値に歌詞を追加します。
  def to_s
    super + " [#{@lyrics}]"
  end
end
```
再度テストしてみます。
```ruby
aSong = KaraokeSong.new("My Way", "Sinatra", 225, "And now, the...")
aSong.to_s  # => "Song: My Way--Sinatra (225) [And now, the...]"
```
これで、歌詞が正しく表示されるようになりました。また、Songクラスに親クラスが明示的に指定されていませんが、Songクラスは暗黙のうちにObjectクラスを親として持っています。これにより、すべてのオブジェクトはObjectクラスを祖先として持ち、そのインスタンスメソッドはすべてのオブジェクトで利用可能です。to_sもその一例で、Objectクラスに35以上のインスタンスメソッドが定義されています。

### 3. 継承とミックスイン

一部のオブジェクト指向プログラミング言語（特にC++）では、複数の親を持つことができる「多重継承」がサポートされています。この技法は強力ですが、継承の階層が曖昧になる可能性があるため、危険な場合もあります。

Javaのような言語では、単一継承がサポートされています。ここでは、クラスは1つの親クラスしか持つことができません。単一継承はよりクリーンで実装が簡単ですが、現実世界では物事が複数のソースから属性を引き継ぐことが多いため（例えば、ボールは「バウンスするもの」でも「球形のもの」でもあります）、その欠点もあります。

Rubyは、単一継承のシンプルさと多重継承の力を兼ね備えた面白くて強力な妥協策を提供します。Rubyクラスは1つの直接の親クラスしか持つことができません。したがって、Rubyは単一継承の言語です。しかし、Rubyクラスは任意の数のミックスインを含むことができ、これが多重継承のような能力を提供します。この方法には多重継承の欠点がないため、制御された多重継承のような機能を提供します。ミックスインについては、98ページから詳しく説明します。

これまでの章ではクラスとそのメソッドを見てきましたが、ここでは実際のオブジェクト、例えば Song クラスのインスタンスについて見ていきます。

### 4. オブジェクトと属性

これまでに作成した Song オブジェクトには、内部状態（例えば、曲のタイトルやアーティスト）が含まれています。その状態はオブジェクトに対してプライベートであり、他のオブジェクトはオブジェクトのインスタンス変数にアクセスできません。一般的に、これは良いことです。なぜなら、それによってオブジェクト自身がその整合性を保つ責任を持つからです。

しかし、完全に秘密主義なオブジェクトはあまり役に立ちません。オブジェクトを作成できても、その後何もできないからです。通常、オブジェクトの状態にアクセスしたり操作したりするためのメソッドを定義します。これにより、外部の世界がオブジェクトとやり取りできるようになります。これらの外部から見えるオブジェクトの側面は、その「属性」と呼ばれます。

私たちの Song オブジェクトの場合、最初に必要なのは、曲名やアーティストを取得する機能（再生中に表示できるように）と、曲の長さを取得する機能（進行バーを表示できるように）です。
```ruby
class Song
  def name
    @name
  end
  def artist
    @artist
  end
  def duration
    @duration
  end
end

aSong = Song.new("Bicylops", "Fleck", 260)
aSong.artist  # => "Fleck"
aSong.name    # => "Bicylops"
aSong.duration  # => 260
```
ここでは、3つのアクセサーメソッドを定義して、3つのインスタンス属性の値を返しています。これは非常に一般的な手法なので、Rubyでは便利なショートカットを提供しています：attr_reader は、これらのアクセサーメソッドを自動的に作成してくれます。
```ruby
class Song
  attr_reader :name, :artist, :duration
end

aSong = Song.new("Bicylops", "Fleck", 260)
aSong.artist  # => "Fleck"
aSong.name    # => "Bicylops"
aSong.duration  # => 260
```
この例では新しいものが登場しています。:artist という構文は、artist に対応する Symbol オブジェクトを返す式です。:artist は変数 artist の名前を意味し、artist はその変数の値を意味します。この例では、アクセサーメソッドを name、artist、duration と名付けました。対応するインスタンス変数 @name、@artist、@duration は自動的に作成されます。これらのアクセサーメソッドは、先に手動で書いたものと全く同じです。

### 5. 書き込み可能な属性

時には、オブジェクトの外部から属性を設定できるようにする必要があります。例えば、曲に最初に関連付けられた再生時間が予測値であると仮定しましょう（例えば、CD情報やMP3データから取得したもの）。曲を初めて再生するときに実際の再生時間を知り、その新しい値をSongオブジェクトに保存します。

C++やJavaなどの言語では、これをセッター関数で行います。
```java
class JavaSong {                     // Javaのコード
  private Duration myDuration;
  public void setDuration(Duration newDuration) {
    myDuration = newDuration;
  }
}
s = new Song(....)
s.setDuration(length)
```
Rubyでは、オブジェクトの属性は他の変数のようにアクセスできます。先ほど見たように、aSong.name というフレーズがその例です。したがって、属性の値を設定したいときにこれらの変数に代入できるのは自然なことです。Rubyでは、これはその通りに動作します（予期しない挙動を避ける原則に従っています）。
```ruby
class Song
  def duration=(newDuration)
    @duration = newDuration
  end
end
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.duration  # => 260
aSong.duration = 257   # 属性に新しい値を設定
aSong.duration  # => 257
```
aSong.duration = 257 という代入は、aSong オブジェクト内の duration= メソッドを呼び出し、257を引数として渡しています。実際、= で終わるメソッド名を定義することで、そのメソッド名が代入の左辺に現れることができるようになります。

再び、Rubyではこれらのシンプルな属性設定メソッドを作成するためのショートカットを提供しています。
```ruby
class Song
  attr_writer :duration
end
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.duration = 257
```

### 6. 仮想属性

これらの属性アクセサメソッドは、単にオブジェクトのインスタンス変数をラップするだけのものではありません。例えば、これまで秒単位で扱っていた再生時間を、分単位や分の小数点部分でアクセスしたい場合があります。
```ruby
class Song
  def durationInMinutes
    @duration / 60.0   # 浮動小数点に強制変換
  end

  def durationInMinutes=(value)
    @duration = (value * 60).to_i
  end
end

aSong = Song.new("Bicylops", "Fleck", 260)
aSong.durationInMinutes  # => 4.333333333
aSong.durationInMinutes = 4.2
aSong.duration  # => 252
```
ここでは、属性メソッドを使って仮想的なインスタンス変数を作成しています。外部から見ると、durationInMinutes は他の属性と同じように見えます。しかし、内部的にはそれに対応するインスタンス変数は存在しません。

これは単なる好奇心からの例ではありません。ベルナール・メイヤーの著書『オブジェクト指向ソフトウェア構築』において、彼はこれを「均一アクセス原則（Uniform Access Principle）」と呼んでいます。インスタンス変数と計算された値の違いを隠すことで、クラスの実装を他の世界から隔離できます。これにより、将来的に実装を変更しても、そのクラスを使用している何百万行ものコードに影響を与えることなく、クラスの使い方に変更を加えることができます。これは大きな利点です。

### 7. クラス変数とクラスメソッド

これまで作成したクラスはすべてインスタンス変数とインスタンスメソッドを含んでいました。インスタンス変数はクラスの特定のインスタンスに関連付けられた変数で、インスタンスメソッドはそれらの変数に対して動作します。しかし、時にはクラス自体が独自の状態を持つ必要があることがあります。これがクラス変数の出番です。


### 8. クラス変数

クラス変数は、クラスのすべてのオブジェクトで共有され、後で説明するクラスメソッドからもアクセスできます。特定のクラスに対してクラス変数は一つだけ存在します。クラス変数の名前は、@@countのように「@」を二つ並べて始まります。グローバル変数やインスタンス変数とは異なり、クラス変数は使用する前に初期化する必要があります。この初期化は、クラス定義の本体で単純な代入として行われることがよくあります。

例えば、私たちのジュークボックスが、各曲が再生された回数を記録したい場合を考えます。このカウントは、おそらくSongオブジェクトのインスタンス変数になります。曲が再生されるたびに、そのインスタンスの値が増加します。しかし、もし全曲の再生回数の合計を知りたい場合、すべてのSongオブジェクトを検索してそのカウントを合計するか、グローバル変数を使ってしまうリスクを冒すことになります。その代わりに、クラス変数を使うことができます。
```ruby
class Song
  @@plays = 0
  def initialize(name, artist, duration)
    @name     = name
    @artist   = artist
    @duration = duration
    @plays    = 0
  end
  def play
    @plays += 1
    @@plays += 1
    "This song: #@plays plays. Total #@@plays plays."
  end
end

デバッグのために、Song#playがこの曲が再生された回数と、すべての曲の合計再生回数を含む文字列を返すようにしています。簡単にテストできます。

s1 = Song.new("Song1", "Artist1", 234)  # test songs..
s2 = Song.new("Song2", "Artist2", 345)
s1.play	# => "This song: 1 plays. Total 1 plays."
s2.play	# => "This song: 1 plays. Total 2 plays."
s1.play	# => "This song: 2 plays. Total 3 plays."
s1.play	# => "This song: 3 plays. Total 4 plays."
```
クラス変数はクラスとそのインスタンスに対してプライベートです。外部からアクセスできるようにしたい場合は、アクセサメソッドを作成する必要があります。このメソッドはインスタンスメソッドであっても、次のセクションに進むためにクラスメソッドであっても構いません。

### 9. クラスメソッド

時には、クラスが特定のオブジェクトに結びつかずに動作するメソッドを提供する必要があります。これまでに、newメソッドがその一例です。このメソッドは新しいSongオブジェクトを作成しますが、特定の曲に関連付けられているわけではありません。
```ruby
aSong = Song.new(....)
```
Rubyのライブラリには、クラスメソッドが数多く存在します。例えば、Fileクラスのオブジェクトは、基盤となるファイルシステムで開かれているファイルを表します。しかし、Fileクラス自体には開かれていないファイルを操作するためのクラスメソッドもいくつかあります。ファイルを削除したい場合は、File.deleteというクラスメソッドを呼び出し、ファイル名を渡します。
```ruby
File.delete("doomedFile")
```
クラスメソッドは、インスタンスメソッドとは定義方法が異なります。クラスメソッドは、メソッド名の前にクラス名とピリオドを置くことで定義されます。
```ruby
class Example
  def instMeth              # インスタンスメソッド
  end

  def Example.classMeth     # クラスメソッド
  end
end
```
ジュークボックスは、曲ごとに料金を請求しますが、分単位ではなく曲単位で料金を設定します。これにより、短い曲の方が長い曲よりも収益性が高くなります。そこで、特定の曲が長すぎてSongListに追加できないようにするためのクラスメソッドをSongListに定義することができます。この制限を設定するために、クラス定数（大文字で始まる定数）をクラス内で初期化します。
```ruby
class SongList
  MaxTime = 5*60           # 5分
  def SongList.isTooLong(aSong)
    return aSong.duration > MaxTime
  end
end
```
以下のように、Songオブジェクトを作成し、SongListクラスのクラスメソッドisTooLongを呼び出すことができます。
```ruby
song1 = Song.new("Bicylops", "Fleck", 260)
SongList.isTooLong(song1)  # => false

song2 = Song.new("The Calling", "Santana", 468)
SongList.isTooLong(song2)
```
### 9. シングルトンとその他のコンストラクタ

時には、Rubyがオブジェクトを作成するデフォルトの方法をオーバーライドしたい場合があります。例えば、私たちのジュークボックスを見てみましょう。ジュークボックスは全国に広がっているため、メンテナンスをできるだけ簡単にしたいと考えています。その要件の一部は、ジュークボックスで起こるすべてのことを記録することです。再生された曲や受け取ったお金、ジュークボックスに注がれた奇妙な液体などです。音楽のためにネットワーク帯域を確保したいため、これらのログファイルはローカルに保存することにします。このため、ログを管理するクラスが必要ですが、ジュークボックスごとに1つのログオブジェクトだけが必要で、すべての他のオブジェクトでそのオブジェクトを共有したいと考えています。

ここで登場するのがシングルトンパターンです。シングルトンパターンを使うことで、ログオブジェクトを作成する唯一の方法はLogger.createを呼び出すことになり、ログオブジェクトが1つだけ作成されることが保証されます。
```ruby
class Logger
  private_class_method :new
  @@logger = nil
  def Logger.create
    @@logger = new unless @@logger
    @@logger
  end
end
```
Loggerのnewメソッドをプライベートにすることで、従来のコンストラクタを使用してログオブジェクトを作成することを防ぎます。その代わりに、Logger.createというクラスメソッドを提供します。このメソッドはクラス変数@@loggerを使用して、ログのインスタンスへの参照を保持し、呼び出すたびにそのインスタンスを返します。

[ここで紹介するシングルトンの実装はスレッドセーフではありません。複数のスレッドが動作している場合、複数のログオブジェクトが作成される可能性があります。スレッドセーフを追加する代わりに、Rubyが提供するシングルトンミックスインを使用するのが一般的です。詳細はページ468に記載されています。] 実際に、メソッドが返すオブジェクト識別子を見て確認することができます。
```ruby
Logger.create.id   # => 537766930
Logger.create.id   # => 537766930
```
クラスメソッドを擬似コンストラクタとして使用することは、クラスのユーザーにとっても便利です。簡単な例として、正多角形を表すShapeクラスを見てみましょう。Shapeのインスタンスは、必要な辺の数と周囲長を指定することで作成されます。
```ruby
class Shape
  def initialize(numSides, perimeter)
    # ...
  end
end
```
しかし、数年後、このクラスが別のアプリケーションで使用され、プログラマーたちは形状を名前で作成し、周囲長ではなく辺の長さを指定することに慣れているとします。この場合、クラスメソッドを追加するだけで対応できます。
```ruby
class Shape
  def Shape.triangle(sideLength)
    Shape.new(3, sideLength*3)
  end

  def Shape.square(sideLength)
    Shape.new(4, sideLength*4)
  end
end
```
クラスメソッドには興味深く強力な使い方がたくさんありますが、それを探ることがジュークボックスを完成させるのを早くするわけではないので、ここで話は終わりにしましょう。

### 10. アクセス制御

クラスインターフェースを設計する際には、クラスが外部に対してどれくらいのアクセスを許可するかを慎重に考慮することが重要です。クラスへのアクセスを過剰に許可すると、アプリケーションの結合度が高くなり、クラスのユーザーがクラスの論理的インターフェースではなく、実装の詳細に依存することになりかねません。良いニュースは、Rubyではオブジェクトの状態を変更する唯一の方法は、そのメソッドの1つを呼び出すことだという点です。メソッドへのアクセスを制御することで、オブジェクトへのアクセスも制御できます。良い指針として、オブジェクトを無効な状態にする可能性のあるメソッドは公開しないことです。Rubyには3つのアクセスレベルがあります。

公開メソッド (sPublic methods): 誰でも呼び出すことができます。アクセス制御はありません。メソッドはデフォルトで公開されており（initializeを除く）、initializeは常にプライベートです。

保護メソッド (Protected methods): 定義したクラスとそのサブクラスのオブジェクトからのみ呼び出すことができます。アクセスは「家族内」で管理されます。

プライベートメソッド (Private methods): 明示的な受け手を指定して呼び出すことはできません。プライベートメソッドは、定義したクラス内およびそのオブジェクト内の直接の子孫クラスからのみ呼び出すことができます。


「protected」と「private」の違いはかなり微妙で、Rubyは他の多くのオブジェクト指向言語とは異なります。もしメソッドが保護されている場合、そのメソッドは定義したクラスの任意のインスタンスまたはそのサブクラスから呼び出すことができます。一方、プライベートメソッドは、呼び出し元オブジェクトの文脈内でのみ呼び出すことができ、他のオブジェクトのプライベートメソッドには直接アクセスできません（たとえそのオブジェクトが呼び出し元と同じクラスであっても）。

Rubyは、他のオブジェクト指向言語とは別の重要な点でも異なります。アクセス制御は静的ではなく、プログラムが実行される際に動的に決定されます。制限されたメソッドを実行しようとした時にのみ、アクセス違反が発生します。

### 11. アクセス制御の指定

クラスやモジュールの定義内で、public、protected、private の3つの関数を使って、メソッドのアクセスレベルを指定します。これらの関数は、2通りの使い方があります。

引数なしで使う場合、3つの関数はその後に定義されたメソッドのデフォルトのアクセス制御を設定します。この動作は、C++ や Java のプログラマーには馴染み深いもので、同様の効果を得るために public などのキーワードを使用します。
```ruby
class MyClass

  def method1    # デフォルトは 'public'
    #...
  end

  protected      # 次のメソッドは 'protected'

  def method2    # 'protected' になります
    #...
  end

  private        # 次のメソッドは 'private'

  def method3    # 'private' になります
    #...
  end

  public         # 次のメソッドは 'public'

  def method4    # 'public' になります
    #...
  end
end
```
また、アクセスレベルを指定する関数にメソッド名を引数として渡すことによって、特定のメソッドのアクセスレベルを設定することもできます。
```ruby
class MyClass

  def method1
  end

  # ... そして続きます

  public    :method1, :method4
  protected :method2
  private   :method3
end
```
クラスの `initialize` メソッドは自動的に `private` として宣言されます。

次にいくつかの例を見てみましょう。例えば、会計システムをモデル化している場合、各デビットに対応するクレジットがあります。このルールを破らないように、デビットとクレジットのメソッドをプライベートにし、外部インターフェースをトランザクションに基づいて定義することができます。
```ruby
class Accounts

  private

    def debit(account, amount)
      account.balance -= amount
    end
    def credit(account, amount)
      account.balance += amount
    end

  public

    #...
    def transferToSavings(amount)
      debit(@checking, amount)
      credit(@savings, amount)
    end
    #...
end
```
`protected` アクセスは、オブジェクトが同じクラスの他のオブジェクトの内部状態にアクセスする必要がある場合に使用されます。例えば、Account オブジェクトが自身の生の残高を比較できるようにしたい場合、他のクラスからはその残高を隠したいときに使います。
```ruby
class Account
  attr_reader :balance       # アクセサーメソッド 'balance'

  protected :balance         # これを保護されたメソッドにします

  def greaterBalanceThan(other)
    return @balance > other.balance
  end
end
```
balance 属性は `protected` であるため、`Account` オブジェクト内でのみアクセス可能です。

### 12. 変数

これまで作成したすべてのオブジェクトを失わないようにするためには、変数を使用してオブジェクトを管理します。変数はオブジェクトへの参照を保持します。

まず、コードで確認してみましょう。
```ruby
person = "Tim"
person.id    # 537771100
person.type  # String
person       # "Tim"
```
最初の行で、Rubyは「Tim」という値を持つ新しいStringオブジェクトを作成します。このオブジェクトへの参照がローカル変数personに格納されます。クイックチェックを行うと、変数は確かに文字列の性質を持ち、オブジェクトID、タイプ、値を持っていることが確認できます。

では、変数はオブジェクトなのでしょうか？

Rubyでは、答えは「いいえ」です。変数は単なるオブジェクトへの参照です。オブジェクトはどこかの大きなプール（ほとんどの場合はヒープ）に浮かんでおり、変数はそのオブジェクトを指し示します。

次に、少し複雑な例を見てみましょう。
```ruby
person1 = "Tim"
person2 = person1
person1[0] = 'J'
person1    # "Jim"
person2    # "Jim"
```
ここで何が起こったのでしょうか？ person1 の最初の文字を変更しましたが、person1 と person2 の両方が「Tim」から「Jim」に変わっています。

これは、変数がオブジェクトへの参照を保持しているという事実に戻ります。person1 を person2 に代入しても、新しいオブジェクトは作成されません。単に person1 のオブジェクト参照を person2 にコピーするだけなので、person1 と person2 は同じオブジェクトを参照していることになります。この点は、図3.1（31ページ）に示されています。

代入はオブジェクトをエイリアス化し、複数の変数が同じオブジェクトを参照する可能性があります。しかし、これがコードに問題を引き起こすことはあるのでしょうか？ それほど頻繁にはないですが（例えば、Javaのオブジェクトも全く同じように動作します）。例えば、図3.1の例では、dup メソッドを使用して String の新しいオブジェクトを作成し、エイリアスを避けることができます。
```ruby
person1 = "Tim"
person2 = person1.dup
person1[0] = "J"
person1    # "Jim"
person2    # "Tim"
```
また、オブジェクトを変更できないようにするためには、freeze メソッドを使用することができます（オブジェクトの凍結については251ページで説明します）。凍結されたオブジェクトを変更しようとすると、Rubyは TypeError の例外を発生させます。
```ruby
person1 = "Tim"
person2 = person1
person1.freeze       # オブジェクトの変更を防止
person2[0] = "J"     # 変更しようとするとエラーが発生
```
出力:
```ruby
prog.rb:4:in `=': can't modify frozen string (TypeError)
	from prog.rb:4
```







オブジェクト志向プログラミングにおいて、扱うものは全て**オブジェクト**で、そこから生み出されるものも全て**オブジェクト**です。
**オブジェクト志向プログラミング**(**OOP**)とは、現実世界をそのまま抽象化してプログラミングに落としていくという思想のプログラミング方法です。
カテゴリーにはそれを**クラス**としてコードに落とし込むことができます。
カテゴリーとは、例えば「料理」「掃除」などだと考えてください。

### 1.1. クラスの構造
**クラス**の中には**ステート**と**メソッド**があります。<br>料理で喩えます。**ステート**は「野菜」「肉」などの食材で、**メソッド**は「焼く」「茹でる」などの具体的な調理方法のことです。<br>掃除で喩えます。**ステート**は「壁」「床」などの対象で、**メソッド**は「雑巾掛け」「掃除機をかける」などの掃除方法のことです。

ステートは名詞、メソッドは動詞

例えば、「**野菜**を**焼く**」と言った時、「**〇〇を**」に来るのは**ステート**で、**〇〇する**に来るのは**メソッド**です。

### 1.2. クラスからインスタンス
**クラス**から**コンストラクタ**を呼び出し、**オブジェクト**(**クラスインスタンス**)を作ります。
```ruby
song1 = Song.new("Ruby Tuesday")
song2 = Song.new("Enveloped in Python")
# and so on
```

### 1.3. インスタンスについて
メソッドは、以下の書き方で呼び出すことができます。
メソッド呼び出しの例
他の言語(Java, C)との、メソッド呼び出しの違いを説明しています。関数に数値を入れてアウトプットを求める他の言語と比べ、Rubyでは常にオブジェクトを中心にメソッドが呼び出されていることが分かります。

## クラスの定義の仕方
* クラス名は大文字から始める。
* メソッド名は小文字から始める
* インスタンス変数は`@`から始める
* `initialize`というインスタンスメソッドは特別。
```ruby
class MyClass
  def initialize(param1, param2, param2)
    @instanceValue1 = ____
    @instanceValue2 = ____
    @instanceValue3 = ____
  end
end
```

* `[クラス名].new`メソッドを実行したらそれに付随して`initialize`メソッドが実行される。
* `.new()`の引数で渡されてた値が，`initialize()`の引数として使われる．
```ruby
classInstanceA = MyClass.new(paramA_1, paramA_2, paramA_3)
classInstanceB = MyClass.new(paramB_1, paramB_2, paramB_3)
classInstanceC = MyClass.new(paramC_1, paramC_2, paramC_3)
```

* クラスの内容を確かめる時は，インスタンスに`inspect`メソッドか`to_s`メソッドをつける．

## オブジェクトと属性(アトリビュート)
### 外部からインスタンス内部の情報にアクセスする方法
* Sole responsibility
  * オブジェクトの内部状況は，インスタンスからしかアクセスできないこと．
  * 

```ruby
class KaraokeSong < Song
  def initialize(name, artist, duration, lyrics)
    super(name, artist, duration)
    @lyrics = lyrics
  end
end
```
> From the examples we've shown so far, you might be wondering about our earlier assertion that Ruby is an object-oriented language. Well, this chapter is where we justify that claim. We're going to be looking at how you create classes and objects in Ruby, and at some of the ways in which Ruby is more powerful than most object-oriented languages. Along the way, we'll be implementing part of our next billion-dollar product, the Internet Enabled Jazz and Blue Grass jukebox.

(この章では、オブジェクト指向特有の「クラス」について説明する)

> After months of work, our highly paid Research and Development folks have determined that our jukebox needs songs. So it seems like a good idea to start off by setting up a Ruby class that represents things that are songs. We know that a real song has a name, an artist, and a duration, so we'll want to make sure that the song objects in our program do, too.
> We'll start off by creating a basic class Song,[As we mentioned on page 9, class names start with an uppercase letter, while method names start with a lowercase letter.] which contains just a single method, `initialize`.
```ruby
class Song
  def initialize(name, artist, duration)
    @name     = name
    @artist   = artist
    @duration = duration
  end
end
```
> `initialize` is a special method in Ruby programs. When you call `Song.new` to create a new `Song` object, Ruby creates an uninitialized object and then calls that object's `initialize` method, passing in any parameters that were passed to `new`. This gives you a chance to write code that sets up your object's state.
> For class `Song`, the `initialize` method takes three parameters. These parameters act just like local variables within the method, so they follow the local variable naming convention of starting with a lowercase letter.
> Each object represents its own song, so we need each of our `Song` objects to carry around its own song name, artist, and duration. This means we need to store these values as instance variables within the object. In Ruby, an instance variable is simply a name preceded by an ``at'' sign (``@''). In our example, the parameter name is assigned to the instance variable @name, artist is assigned to @artist, and duration (the length of the song in seconds) is assigned to @duration.
> Let's test our spiffy new class.
```ruby
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.inspect	»	"#<Song:0x401b4924 @duration=260, @artist=\"Fleck\", @name=\"Bicylops\">"
```
> Well, it seems to work. By default, the inspect message, which can be sent to any object, dumps out the object's id and instance variables. It looks as though we have them set up correctly.
> Our experience tells us that during development we'll be printing out the contents of a Song object many times, and inspect's default formatting leaves something to be desired. Fortunately, Ruby has a standard message, to_s, which it sends to any object it wants to render as a string. Let's try it on our song.
```ruby
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.to_s	»	"#<Song:0x401b499c>"
```
> That wasn't too useful---it just reported the object id. So, let's override to_s in our class. As we do this, we should also take a moment to talk about how we're showing the class definitions in this book.
> In Ruby, classes are never closed: you can always add methods to an existing class. This applies to the classes you write as well as the standard, built-in classes. All you have to do is open up a class definition for an existing class, and the new contents you specify will be added to whatever's there.
> This is great for our purposes. As we go through this chapter, adding features to our classes, we'll show just the class definitions for the new methods; the old ones will still be there. It saves us having to repeat redundant stuff in each example. Obviously, though, if you were creating this code from scratch, you'd probably just throw all the methods into a single class definition.


### Inheritance and Messages

> Inheritance allows you to create a class that is a refinement or specialization of another class. For example, our jukebox has the concept of songs, which we encapsulate in class `Song`. Then marketing comes along and tells us that we need to provide karaoke support. A karaoke song is just like any other (there's no vocal on it, but that doesn't concern us). However, it also has an associated set of lyrics, along with timing information. When our jukebox plays a karaoke song, the lyrics should flow across the screen on the front of the jukebox in time with the music.

> An approach to this problem is to define a new class, `KaraokeSong`, which is just like `Song`, but with a lyric track.

```ruby
class KaraokeSong < Song
  def initialize(name, artist, duration, lyrics)
    super(name, artist, duration)
    @lyrics = lyrics
  end
end
```

---

> The "`< Song`" on the class definition line tells Ruby that a `KaraokeSong` is a *subclass* of `Song`. (Not surprisingly, this means that `Song` is a *superclass* of `KaraokeSong`. People also talk about parent-child relationships, so `KaraokeSong`'s parent would be `Song`.) For now, don't worry too much about the `initialize` method; we'll talk about that `super` call later.
Let's create a `KaraokeSong` and check that our code worked. (In the final system, the lyrics will be held in an object that includes the text and timing information. To test out our class, though, we'll just use a string. This is another benefit of untyped languages---we don't have to define everything before we start running code.

| `aSong = KaraokeSong.new("My Way", "Sinatra", 225, "And now, the...")` |  |  |
| --- | --- | --- |
| `aSong.to_s` | » | `"Song: My Way--Sinatra (225)"` |

> Well, it ran, but why doesn't the `to_s` method show the lyric?
> The answer has to do with the way Ruby determines which method should be called when you send a message to an object. When Ruby compiles the method invocation `aSong.to_s`, it doesn't actually know where to find the method `to_s`. Instead, it defers the decision until the program is run. At that time, it looks at the class of `aSong`. If that class implements a method with the same name as the message, that method is run. Otherwise, Ruby looks for a method in the parent class, and then in the grandparent, and so on up the ancestor chain. If it runs out of ancestors without finding the appropriate method, it takes a special action that normally results in an error being raised.

*[In fact, you can intercept this error, which allows you to fake out methods at runtime. This is described under [`Object#method_missing`](https://ruby-doc.com/docs/ProgrammingRuby/html/ref_c_object.html#Object.method_missing) on page 355.]*

> So, back to our example. We sent the message `to_s` to `aSong`, an object of class `KaraokeSong`. Ruby looks in `KaraokeSong` for a method called `to_s`, but doesn't find it. The interpreter then looks in `KaraokeSong`'s parent, class `Song`, and there it finds the `to_s` method that we defined on page 18. That's why it prints out the song details but not the lyrics---class `Song`doesn't know anything about lyrics.

> Let's fix this by implementing `KaraokeSong#to_s`. There are a number of ways to do this. Let's start with a bad way. We'll copy the `to_s` method from `Song` and add on the lyric.

| `class KaraokeSong` |  |  |
| --- | --- | --- |
| `# ...` |  |  |
| `def to_s` |  |  |
| `"KS: #{@name}--#{@artist} (#{@duration}) [#{@lyrics}]"` |  |  |
| `end` |  |  |
| `end` |  |  |
| `aSong = KaraokeSong.new("My Way", "Sinatra", 225, "And now, the...")` |  |  |
| `aSong.to_s` | » | `"KS: My Way--Sinatra (225) [And now, the...]"` |

> We're correctly displaying the value of the `@lyrics` instance variable. To do this, the subclass directly accesses the instance variables of its ancestors. So why is this a bad way to implement `to_s`? The answer has to do with good programming style (and something called *decoupling*). By poking around in our parent's internal state, we're tying ourselves tightly to its implementation. Say we decided to change `Song` to store the duration in milliseconds. Suddenly, `KaraokeSong` would start reporting ridiculous values. The idea of a karaoke version of ``My Way'' that lasts for 3750 minutes is just too frightening to consider.
> We get around this problem by having each class handle its own internal state. When `KaraokeSong#to_s` is called, we'll have it call its parent's `to_s` method to get the song details. It will then append to this the lyric information and return the result. The trick here is the Ruby keyword `super`". When you invoke `super` with no arguments, Ruby sends a message to the current object's parent, asking it to invoke a method of the same name as the current method, and passing it the parameters that were passed to the current method. Now we can implement our new and improved `to_s`.

| `class KaraokeSong < Song` |  |  |
| --- | --- | --- |
| `# Format ourselves as a string by appending` |  |  |
| `# our lyrics to our parent's #to_s value.` |  |  |
| `def to_s` |  |  |
| `super + " [#{@lyrics}]"` |  |  |
| `end` |  |  |
| `end` |  |  |
| `aSong = KaraokeSong.new("My Way", "Sinatra", 225, "And now, the...")` |  |  |
| `aSong.to_s` | » | `"Song: My Way--Sinatra (225) [And now, the...]"` |

> We explicitly told Ruby that `KaraokeSong` was a subclass of `Song`, but we didn't specify a parent class for `Song` itself. If you don't specify a parent when defining a class, Ruby supplies class `Object` as a default. This means that all objects have `Object` as an ancestor, and that `Object`'s instance methods are available to every object in Ruby. Back on page 18 we said that `to_s` is available to all objects. Now we know why; `to_s` is one of more than 35 instance methods in class `Object`. The complete list begins on page 351.

> ### **Inheritance and Mixins**
> Some object-oriented languages (notably C++) support multiple inheritance, where a class can have more than one immediate parent, inheriting functionality from each. Although powerful, this technique can be dangerous, as the inheritance hierarchy can become ambiguous.
Other languages, such as Java, support single inheritance. Here, a class can have only one immediate parent. Although cleaner (and easier to implement), single inheritance also has drawbacks---in the real world things often inherit attributes from multiple sources (a ball is both a *bouncing thing* and a *spherical thing* , for example).
Ruby offers an interesting and powerful compromise, giving you the simplicity of single inheritance and the power of multiple inheritance. A Ruby class can have only one direct parent, and so Ruby is a single-inheritance language. However, Ruby classes can include the functionality of any number of mixins (a mixin is like a partial class definition). This provides a controlled multiple-inheritance-like capability with none of the drawbacks. We'll explore mixins more beginning on page 98.
So far in this chapter we've been looking at classes and their methods. Now it's time to move on to the objects, such as the instances of class `Song`.

### **Objects and Attributes**
The `Song` objects we've created so far have an internal state (such as the song title and artist). That state is private to those objects---no other object can access an object's instance variables. In general, this is a Good Thing. It means that the object is solely responsible for maintaining its own consistency.

However, an object that is totally secretive is pretty useless---you can create it, but then you can't do anything with it. You'll normally define methods that let you access and manipulate the state of an object, allowing the outside world to interact with the object. These externally visible facets of an object are called its *attributes*. For our `Song` objects, the first thing we may need is the ability to find out the title and artist (so we can display them while the song is playing) and the duration (so we can display some kind of progress bar).

| `class Song` |  |  |
| --- | --- | --- |
| `def name` |  |  |
| `@name` |  |  |
| `end` |  |  |
| `def artist` |  |  |
| `@artist` |  |  |
| `end` |  |  |
| `def duration` |  |  |
| `@duration` |  |  |
| `end` |  |  |
| `end` |  |  |
| `aSong = Song.new("Bicylops", "Fleck", 260)` |  |  |
| `aSong.artist` | » | `"Fleck"` |
| `aSong.name` | » | `"Bicylops"` |
| `aSong.duration` | » | `260` |

Here we've defined three accessor methods to return the values of the three instance attributes. Because this is such a common idiom, Ruby provides a convenient shortcut: `attr_reader` creates these accessor methods for you.

| `class Song` |  |  |
| --- | --- | --- |
| `attr_reader :name, :artist, :duration` |  |  |
| `end` |  |  |
| `aSong = Song.new("Bicylops", "Fleck", 260)` |  |  |
| `aSong.artist` | » | `"Fleck"` |
| `aSong.name` | » | `"Bicylops"` |
| `aSong.duration` | » | `260` |

This example has introduced something new. The construct `:artist` is an expression that returns a `Symbol` object corresponding to `artist`. You can think of `:artist` as meaning the *name* of the variable `artist`, while plain `artist` is the *value* of the variable. In this example, we named the accessor methods `name`, `artist`, and `duration`. The corresponding instance variables, `@name`, `@artist`, and `@duration`, will be created automatically. These accessor methods are identical to the ones we wrote by hand earlier.

#### **Writable Attributes**

Sometimes you need to be able to set an attribute from outside the object. For example, let's assume that the duration that is initially associated with a song is an estimate (perhaps gathered from information on a CD or in the MP3 data). The first time we play the song, we get to find out how long it actually is, and we store this new value back in the `Song` object.
In languages such as C++ and Java, you'd do this with *setter functions*.

```java
class JavaSong {                     // Java code
  private Duration myDuration;
  public void setDuration(Duration newDuration) {
    myDuration = newDuration;
  }
}
s = new Song(....)
s.setDuration(length)
```

---

In Ruby, the attributes of an object can be accessed as if they were any other variable. We've seen this above with phrases such as `aSong.name`. So, it seems natural to be able to assign to these variables when you want to set the value of an attribute. In keeping with the Principle of Least Surprise, that's just what you do in Ruby.

| `class Song` |  |  |
| --- | --- | --- |
| `def duration=(newDuration)` |  |  |
| `@duration = newDuration` |  |  |
| `end` |  |  |
| `end` |  |  |
| `aSong = Song.new("Bicylops", "Fleck", 260)` |  |  |
| `aSong.duration` | » | `260` |
| `aSong.duration = 257   # set attribute with updated value` |  |  |
| `aSong.duration` | » | `257` |

The assignment "`aSong.duration = 257`" invokes the method `duration=` in the `aSong` object, passing it `257` as an argument. In fact, defining a method name ending in an equals sign makes that name eligible to appear on the left-hand side of an assignment.

Again, Ruby provides a shortcut for creating these simple attribute setting methods.
```ruby
class Song
  attr_writer :duration
end
aSong = Song.new("Bicylops", "Fleck", 260)
aSong.duration = 257
```

---

#### **Virtual Attributes**

These attribute accessing methods do not have to be just simple wrappers around an object's instance variables. For example, you might want to access the duration in minutes and fractions of a minute, rather than in seconds as we've been doing.

| `class Song` |  |  |
| --- | --- | --- |
| `def durationInMinutes` |  |  |
| `@duration/60.0   # force floating point` |  |  |
| `end` |  |  |
| `def durationInMinutes=(value)` |  |  |
| `@duration = (value*60).to_i` |  |  |
| `end` |  |  |
| `end` |  |  |
| `aSong = Song.new("Bicylops", "Fleck", 260)` |  |  |
| `aSong.durationInMinutes` | » | `4.333333333` |
| `aSong.durationInMinutes = 4.2` |  |  |
| `aSong.duration` | » | `252` |

Here we've used attribute methods to create a virtual instance variable. To the outside world, `durationInMinutes` seems to be an attribute like any other. Internally, though, there is no corresponding instance variable.

This is more than a curiosity. In his landmark book *Object-Oriented Software Construction*, Bertrand Meyer calls this the *Uniform Access Principle*. By hiding the difference between instance variables and calculated values, you are shielding the rest of the world from the implementation of your class. You're free to change how things work in the future without impacting the millions of lines of code that use your class. This is a big win.

## stx-v-method

`yield`メソッドを使えば，メソッド内からブロックを呼び出せる．
```ruby
def takeBlock(p1)
  if block_given?
    yield
  else
    e1
  end
end
```
### 定義
#### 範囲
1. `def`から始まって`end`に終わります．

#### 文字の慣習
1. メソッド名は小文字から始まる
1. 終わりの記号
    1. `!`: 何か予想外の挙動をしうるメソッドの名前
    1. `?`: クエリ処理をするメソッドの名前

#### 引数
1. 引数はローカル変数である
    1. 引数の`( )`は，紛らわしくない場合は省略することができるが，非推奨
    1. In particular, you must use parentheses on a method call that is itself a parameter to another method call (unless it is the last parameter).
1. デフォルト値(呼び出し側が引数の指定されなかった場合に渡される値)
1. 通常の引数の後にパラメータ名の前にアスタリスク`*`を配置します。
    1. 可変個数の引数をメソッドに渡したい場合
    1. 複数の引数をまとめて扱いたい場合
1. 最後の引数の前に`&`をつけると，関連付けられたブロックは`Proc`オブジェクトに変換され、そのオブジェクトがパラメータに割り当てられます。

#### ボディ
1. Ruby表現
1. 許容されないもの
    1. インスタンスメソッド
    1. クラス
    1. モジュール

#### 出力
1. 最後に実行された処理の結果が出力される
1. `return`文で明示的に指定されたものも出力される

```ruby
def takeBlock(p1)
  if block_given?
    yield(p1)
  else
    p1
  end
end
```

```ruby
takeBlock("no block")
takeBlock("no block") { |s| s.sub(/no /, '') }
```

```ruby
class TaxCalculator
  def initialize(name, &block)
    @name, @block = name, block
  end
  def getTax(amount)
    "#@name on #{amount} = #{ @block.call(amount) }"
  end
end

tc = TaxCalculator.new("Sales tax") { |amt| amt * 0.075 }
tc.getTax(100)	# "Sales tax on 100 = 7.5"
tc.getTax(250)	# "Sales tax on 250 = 18.75"
```

### 呼び出し
#### 呼び出す方法
以下の4行は全て同じアウトプット。
だけど、各個を使うのかオススメ。複雑なコードになると、主従関係がややこしくため。
```text
puts sayGoodnight "John-Boy"
puts sayGoodnight("John-Boy")
puts(sayGoodnight "John-Boy")
puts(sayGoodnight("John-Boy"))
```

メソッドが呼び出される時，必ずブロックと関連づけられる．
メソッド内から呼びだされる時は`yield`を使う．

1. 以下の2つは必須で書く
    1. レシーバ(クラス/モジュールメソッド/メソッド)を書く(省略すると，最新のオブジェクト(`self.`)に設定される)
    1. メソッド名を書くことによって呼び出すことができる．
1. 任意で以下のものも書くことができる
    1. 引数
    1. 関連づけられたブロック

```ruby
receiber.methodName(parameters) { associatedBlock }
```

#### 引数
* 集合の前に`*`をおくことで，それを分解して引数として渡すことができる．

```ruby
def five(a, b, c, d, e)
  "I was passed #{a} #{b} #{c} #{d} #{e}"
end

five(1, 2, 3, 4, 5)
# => "I was passed 1 2 3 4 5"

five(1, 2, 3, *['a', 'b'])
# => "I was passed 1 2 3 a b"

five(*(10..14).to_a)
# => "I was passed 10 11 12 13 14"
```

## stx-v-methods-string

### 文字列操作の基本
#### Rubyにおける文字列の取り扱い
例えば、インターネットからもローカルハードドライブからも曲を再生できるジュークボックスを考えてみましょう。インターネット接続が切れても音楽を再生できるようにします。  曲は以下のような形式で保存されています。  
- ファイルパス  
- 再生時間  
- アーティスト  
- タイトル  

**データ例:**
```
/jazz/j00132.mp3  | 3:45 | Fats Waller     | Ain't Misbehavin'
/jazz/j00319.mp3  | 2:58 | Louis Armstrong | Wonderful World
/bgrass/bg0732.mp3| 4:09 | Strength in Numbers | Texas Red
```

#### **1. 行をフィールドに分割する**
`String#split`メソッドを使用して、行を区切り文字で分割します。この例では、正規表現 `/\s*\|\s*/` を使い、縦線（`|`）で区切られたトークンに分割しています。  
また、行末の改行を削除するために `String#chomp` を使用します。

**コード例:**
```ruby
songs = SongList.new
songFile.each do |line|
  file, length, name, title = line.chomp.split(/\s*\|\s*/)
  songs.append Song.new(title, name, length)
end
puts songs[1]
```

**出力:**
```text
Song: Wonderful World--Louis Armstrong (2:58)
```

#### **2. 不要な空白の削除**
ファイルのカラム形式では、アーティスト名に不要な空白が含まれます。これを `String#squeeze` メソッドで削除します。`squeeze!`を使うことで、文字列を直接変更できます。

**更新後のコード:**
```ruby
songs = SongList.new
songFile.each do |line|
  file, length, name, title = line.chomp.split(/\s*\|\s*/)
  name.squeeze!(" ")
  songs.append Song.new(title, name, length)
end
puts songs[1]
```

**出力:**
```
Song: Wonderful World--Louis Armstrong (2:58)
```

#### **3. 時間を秒に変換する**
`2:58` のような時間を秒に変換するために、`String#scan` メソッドを使用します。正規表現 `/\d+/` を使って、数字のシーケンスを抽出します。

**最終コード:**
```ruby
songs = SongList.new
songFile.each do |line|
  file, length, name, title = line.chomp.split(/\s*\|\s*/)
  name.squeeze!(" ")
  mins, secs = length.scan(/\d+/)
  songs.append Song.new(title, name, mins.to_i * 60 + secs.to_i)
end
puts songs[1]
```

**出力:**
```
Song: Wonderful World--Louis Armstrong (178)
```

#### **4. キーワード検索によるインデックス作成**

##### **インデックスの作成**
ジュークボックスでは、曲名やアーティスト名で検索できる機能をサポートしています。これを実現するために、`WordIndex` クラスを使い、文字列内のすべての単語（2文字以上）をインデックスします。

**コード例:**
```ruby
class WordIndex
  def initialize
    @index = Hash.new(nil)
  end

  def index(anObject, *phrases)
    phrases.each do |aPhrase|
      aPhrase.scan(/\w[-\w']*/) do |aWord|
        aWord.downcase!
        @index[aWord] ||= []
        @index[aWord].push(anObject)
      end
    end
  end

  def lookup(aWord)
    @index[aWord.downcase]
  end
end
```

##### **SongListクラスの拡張**
`SongList` クラスを `WordIndex` クラスと統合し、曲が追加されると自動的にインデックスされるようにします。

**更新後のクラス:**

```ruby
class SongList
  def initialize
    @songs = Array.new
    @index = WordIndex.new
  end

  def append(aSong)
    @songs.push(aSong)
    @index.index(aSong, aSong.name, aSong.artist)
    self
  end

  def lookup(aWord)
    @index.lookup(aWord)
  end
end
```

##### **実装のテスト**

**テストコード:**
```ruby
songs = SongList.new
songFile.each do |line|
  file, length, name, title = line.chomp.split(/\s*\|\s*/)
  name.squeeze!(" ")
  mins, secs = length.scan(/\d+/)
  songs.append Song.new(title, name, mins.to_i * 60 + secs.to_i)
end

puts songs.lookup("Fats")
puts songs.lookup("ain't")
puts songs.lookup("RED")
puts songs.lookup("WoRlD")
```

**出力:**
```
Song: Ain't Misbehavin'--Fats Waller (225)
Song: Ain't Misbehavin'--Fats Waller (225)
Song: Texas Red--Strength in Numbers (249)
Song: Wonderful World--Louis Armstrong (178)
```
