---
title: AI・自然言語処理 (画像の書き起こし)
genre: ai
---

## AI、機械学習、深層学習の関係 (インフォグラフィック) (`ai.md`)

> Source: `notes/images/ai.png`

入れ子状の3つの帯で、年代とともに範囲が狭まる3概念を示す。

| 概念 | 説明 | 年代の始まり |
| --- | --- | --- |
| ARTIFICIAL INTELLIGENCE | Early artificial intelligence stirs excitement. | 1950's |
| MACHINE LEARNING | Machine learning begins to flourish. | 1980's |
| DEEP LEARNING | Deep learning breakthroughs drive AI boom. | 2010's |

目盛り: 1950's / 1960's / 1970's / 1980's / 1990's / 2000's / 2010's

Since an early flush of optimism in the 1950s, smaller subsets of artificial intelligence - first machine learning, then deep learning, a subset of machine learning - have created ever larger disruptions.

## NLP 手書きノート: INPUT / MODEL / OUTPUT の整理 (`image-1717980038485-jpg4632277557726858901.md`)

> Source: `notes/images/image-1717980038485-jpg4632277557726858901.jpg`

NLP

　①INPUT　　　　②MODEL　　　　(OUTPUT)

①-a word　　　　②-a language model

①-a-(i) feature func.　②-a-(i) n-gram LM

　　(ii) word-context matrix, FastText　　(ii) neural LM
　　(iii) (ii) -> SVD　　　o 自然さ判定
　　(iv) word2vec　　　　o テキスト生成
　　　1. CBoW　　　　　　o 事前学習済み
　　　2. Skip-Gram
　　　negative sampling (1. と 2. にかかる)

①-b phrases

①-b-(i)
　　(ii)
　　(iii) fRNN
　　(iv) bRNN
　　(v) 双方向RNN
　　(vi) 多層RNN
　　(vii) average pooling
　　(viii) max pooling
　　(ix) LSTM
　　(x) GRU
　　(xi) CNN

補足: (i) と (ii) の項目名は空欄のまま。negative sampling は CBoW / Skip-Gram を括る記号から矢印で引かれている。

## 絵文字のワンホットベクトル化 (スライド) (`meetings-screenshot-2024-06-28-at-18-19-50.md`)

> Source: `notes/images/meetings-screenshot-2024-06-28-at-18-19-50.png`

左の表は感情のラベルごとに絵文字を3つずつ並べたもの。

| ラベル | 絵文字 |
| --- | --- |
| Happy | 笑顔 / 投げキス / ハートに囲まれた笑顔 |
| Sad | 泣き顔 / 目を閉じた苦い顔 / 舌を出した顔 |
| Excited | 大笑い / パーティー顔 / 投げキス |
| Sick | 泣き顔 / 嘔吐する顔 / マスクの顔 |

右の説明

The emoji vectors for the emojis will be: [happy, sad, excited, sick]

- 投げキス = [1, 0, 1, 0]
- 泣き顔 = [0, 1, 0, 1]
- マスクの顔 = [0, 1, 0, 1]
- ....

## 講演スライド「付録: 用語の解説1」(LLM fine tuning) (`postedit.md`)

> Source: `notes/images/postedit.jpg`

オンライン講演の画面をタブレットで表示し、それを撮影した写真。右下に参加者のカメラ映像が小さく重なる。

付録：用語の解説1

左段

注1) LLM fine tuning

LLM (Large Language Model) の fine-tuning は、事前学習済みの大規模言語モデルを特定のタスクや領域に適応させるプロセスです。以下に、LLM fine-tuning の解説を提供します。

Fine-tuning の目的:
特定のタスクや領域に対するモデルの性能向上
ドメイン固有の知識や言語スタイルの獲得
新しい機能や能力の追加

Fine-tuning のプロセス:
a. データ準備:
タスク固有のデータセットの収集
データのクリーニングと前処理
適切なフォーマットへの変換

b. モデルの選択:
適切な事前学習済みモデルの選択 (例：Lama3など)
モデルアーキテクチャの検討

c. ハイパーパラメータの設定:
学習率、バッチサイズ、エポック数などの調整
最適化アルゴリズムの選択

d. 学習プロセス:
準備したデータセットを使用してモデルを学習
損失関数の監視と学習の進捗確認
過学習を防ぐための正則化技術の適用

e. 評価と反復:
モデルの性能評価
必要に応じてハイパーパラメータの調整や追加データの収集

右段

Fine-tuning の手法:
a. Full Fine-tuning:
モデル全体のパラメータを更新
計算コストが高いが、高い適応性を実現

b. Parameter-Efficient Fine-tuning (PEFT):
LoRA (Low-Rank Adaptation) => 内山様講演
Adapter Layers
Prefix Tuning
これらの手法は、一部のパラメータのみを更新し、効率的な学習を実現

Fine-tuning の利点:
タスク固有の性能向上
少ないデータでも効果的な学習が可能
転移学習による効率的なモデル開発

Fine-tuning の課題:
過学習のリスク (Instructionインテリジェンスの喪失など)
計算リソースの要求
適切なデータセットの確保

最新のトレンド:
In-Context翻訳やFew-shot learning と fine-tuning の組み合わせ
Continual learning (継続的学習) の研究
マルチタスク fine-tuning

LLM fine-tuning は、汎用的な言語モデルを特定のニーズに適応させる[判読不能]切に実施することで、モデルの性能を大幅に向上させ、特定のタスクや[判読不能]達成することができます。

スライド下部のフッター: 翻訳におけるLLMの活用　25
