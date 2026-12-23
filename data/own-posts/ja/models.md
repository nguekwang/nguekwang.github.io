---
title: AI models 2
genre: ai
---

<aside>
 言語モデル（系列変換モデル）は兎に角、生成確率を計算するだけ！

言語モデルはLM(N-gram LMとNeural LM)やSeq2seqに大分され、その中でも沢山ある。しかし結局は全て、$P(y_{t}|Y_{0:t-1})$をどうモデル化するかの違いである。

</aside>

# Formulation

$$
P(\boldsymbol{Y})=P(y_{0})\prod ^{T+1}_{t=1}P(y_{t}|\boldsymbol{Y}_{0:t-1})\\{}\\P(y_{t}|Y_{0:t-1})
$$

$P(\boldsymbol{Y})=P(y_{0})\prod ^{T+1}_{t=1}P(y_{t}|\boldsymbol{Y}_{0:t-1})\\P(y_{t}|Y_{0:t-1})$の計算方法とモデル化の方法によってLMの特徴が決まる。

$\boldsymbol{Y}=(y_{1}, y_{2},..., y_{T})$

->精度が良い言語モデルは、$P(y_{t}|Y_{0:t-1})$を精度よくモデル化したもの。

1. N-gram LM

$P(y_{t}|Y_{0:t-1})\approx P(y_{t}|\boldsymbol{Y}_{t-n+1:t-1})$

1. 
- evaluation
    
    
- the usage
    
    
    
    

## List of language model

- 1. Language Model
    
    <aside>
     Model the probability of generating text or words
    
    </aside>
    
    
    ### Neural LM
    
    
    
    
    ### Sequence
    
    <aside>
     系列変換モデルは、言語モデルに「入力文」という条件が付いた条件付き言語モデルといえる。つまり、系列変換モデルは言語モデルから独立した何か特別なものではなく、言語モデルの延長線上にある。
    
    </aside>

---

# Corpus

# `Tagged` or `Raw`

## Tagged corpus(Annotated corpus, Labeled corpus)

## Raw corpus(Unannotated corpus, Unlabeled corpus)

---

# `Multilingual` or `Monolingual`

### Multilingual corpus

Translation corpus

Parallel corpus

---

# N-gram LM

$n$グラム言語モデルでは、コーパスに出現する全ての$n$グラムのデータを保持することになる。

->語彙サイズが$|\mathbb{V}|$の場合、$|\mathbb{V}|^{n}$通りの$n$グラムが要る。グラム数を増やすと、語彙データの数がExponentially 増えてしまう。

->そのため、グラム数は固定する。

---

# Seq2seq Model

(Conditional Language Model)

## Encoder

入力文を読み込んで出力文を生成するのに必要な情報を作成する

入力文の各単語の単語ベクトルを受け取り、ネットワークにより合成する

Encoderの出力は$h_{i}$である。

$i$番目の単語に対応するベクトル$h_{i}$を並べたもの$H$

## Decoder

1. Get $\boldsymbol{H}$
2. Generate a sentence

## Attention mechanism

---

# Reinforcement Learning

教師あり：データ<->（この間だけ！）ラベル、正解率

強化学習：状態、行動、収益、全ての交流を学ぶ。

教師あり学習との共通点

教師あり学習との相違点

1. 状態・行動の次に「次の状態」がある。
    
    強化学習では、後ろが全部影響受ける。
    
    状態同士が相関する。（教師あり学習ではすべての状態が独立）
    
2. 収益がわかるまで時間差がある。

To maximize the profit, select the action regarding. the state.

$$
収益：報酬の合計\\g=\sum{r_{x}}
$$

ex) 動画サイト。利益：合計の試聴時間。報酬：一回の試聴時間。

ex) 将棋や囲碁。勝ったら１点、負けたらマイナス１点。そして数字を高める。

|  | policy | Markov Decision Process  |
| --- | --- | --- |
|  | controllable | uncontrollable |
|  | S->A | A->S |

状態に応じて行動変える

uncontrollable: 行動によって次の状態になる・報酬もらえる。

情報はデータで処理

Generalized policy iteration

試す、データ集める、学習する

行動によって報酬がもらえる

裏で牛耳る価値関数V.Q.

---

# Linear Search
1. 
```js
function linearSearch(array, target) {
    for (let i = 0; i < array.length; i++) {
        if (array[i] === target) {
            return i; // Return the index of the target element
        }
    }
    return -1; // Return -1 if the target is not found
}

// Example usage:
const numbers = [5, 3, 8, 4, 2];
const target = 4;
const result = linearSearch(numbers, target);

if (result !== -1) {
    console.log(`Element found at index: ${result}`);
} else {
    console.log("Element not found");
}
```
# Binary Tree Search
```js
class TreeNode {
    constructor(value) {
        this.value = value;
        this.left = null;
        this.right = null;
    }
}

class BinarySearchTree {
    constructor() {
        this.root = null;
    }

    // Insert a new value into the binary search tree
    insert(value) {
        const newNode = new TreeNode(value);
        if (this.root === null) {
            this.root = newNode;
            return this;
        }
        let currentNode = this.root;
        while (true) {
            if (value < currentNode.value) {
                // Go left
                if (currentNode.left === null) {
                    currentNode.left = newNode;
                    return this;
                }
                currentNode = currentNode.left;
            } else {
                // Go right
                if (currentNode.right === null) {
                    currentNode.right = newNode;
                    return this;
                }
                currentNode = currentNode.right;
            }
        }
    }

    // Search for a value in the binary search tree
    search(value) {
        if (this.root === null) return false; // Tree is empty
        let currentNode = this.root;

        while (currentNode) {
            if (value === currentNode.value) {
                return true; // Value found
            } else if (value < currentNode.value) {
                currentNode = currentNode.left; // Go left
            } else {
                currentNode = currentNode.right; // Go right
            }
        }
        return false; // Value not found
    }
}

// Example usage:
const bst = new BinarySearchTree();
bst.insert(10);
bst.insert(5);
bst.insert(15);
bst.insert(3);
bst.insert(7);
bst.insert(12);
bst.insert(18);

const targetValue = 7;
const found = bst.search(targetValue);

if (found) {
    console.log(`Value ${targetValue} found in the binary search tree.`);
} else {
    console.log(`Value ${targetValue} not found in the binary search tree.`);
}
```
# Hash Search
