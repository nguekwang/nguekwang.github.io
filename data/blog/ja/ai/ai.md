---
title: AI モデル 1
---

AI の大規模言語モデル（LLM）と小規模言語モデル（SLM）を、提供形態ごとに列挙・整理したものである。ローカルで動かせるモデルとその実行環境（ランタイム）も含む。

分類は大きく次の4層で捉える。

| 層 | 説明 | 代表例 |
| --- | --- | --- |
| ① クラウド・プロプライエタリ | 重みは非公開。API 経由で利用 | Claude, GPT, Gemini, Grok |
| ② オープンウェイト | 重みが公開され、DL して自前運用が可能 | Llama, Qwen, Mistral, DeepSeek, Gemma |
| ③ ローカル SLM | 数M〜十数B。PC / スマホ / エッジで動く小型モデル | Phi, Gemma nano, Qwen 0.5–3B, SmolLM |
| ④ ランタイム / ツール | ①〜③を動かす実行基盤 | Ollama, llama.cpp, vLLM, LM Studio |

> 注: モデルの世代交代は非常に速い。以下は 2026 年時点の整理であり、最新は各社の公式ページで確認すること。

---

## ① クラウド・プロプライエタリ LLM

重みは非公開で、API またはチャット UI 経由で使う商用モデル。

### Anthropic — Claude

最新は Claude 5 系・Opus 4.8 系。API では正確なモデル ID 文字列を使う（日付サフィックスは付けない）。

| モデル | モデル ID | コンテキスト | 位置づけ |
| --- | --- | --- | --- |
| Claude Fable 5 | `claude-fable-5` | 1M | 最上位。最難関の推論・長時間エージェント |
| Claude Opus 4.8 | `claude-opus-4-8` | 1M | 高性能・高自律。既定の Opus |
| Claude Opus 4.7 | `claude-opus-4-7` | 1M | 前世代 Opus |
| Claude Sonnet 5 | `claude-sonnet-5` | 1M | 速度と知能のバランス。コーディングに強い |
| Claude Sonnet 4.6 | `claude-sonnet-4-6` | 1M | 前世代 Sonnet |
| Claude Haiku 4.5 | `claude-haiku-4-5` | 200K | 最速・最安。軽量タスク向け |

- 特徴: adaptive thinking（`thinking: {type:"adaptive"}`）、effort パラメータ（low〜max）、ツール使用、MCP、prompt caching。
- 提供: 一次 API / Amazon Bedrock / Google Vertex AI / Microsoft Foundry / AWS。

### OpenAI — GPT / o シリーズ

| 系統 | 代表モデル | 位置づけ |
| --- | --- | --- |
| GPT | GPT-5 系, GPT-4.1, GPT-4o | 汎用・マルチモーダル |
| o (推論) | o3, o4-mini | 推論特化（chain-of-thought 強化） |
| 小型 | GPT-4o mini, o4-mini | 低コスト・低遅延 |
| 音声 | GPT-4o Realtime / Audio | 音声対話 |

### Google — Gemini

| モデル | 位置づけ |
| --- | --- |
| Gemini 2.5 Pro | 最上位・長コンテキスト（〜1M+） |
| Gemini 2.5 Flash | 高速・低コスト |
| Gemini 2.5 Flash-Lite | 最軽量 |

- Google AI Studio / Vertex AI で提供。ネイティブにマルチモーダル（画像・音声・動画）。

### xAI — Grok

| モデル | 位置づけ |
| --- | --- |
| Grok 4 | 最上位・推論強化 |
| Grok 4 Fast / mini | 低コスト |

### その他クラウド商用

| 提供 | モデル | 備考 |
| --- | --- | --- |
| Amazon | Nova (Pro / Lite / Micro) | Bedrock ネイティブ |
| Cohere | Command R+ / Command A | RAG・企業向け |
| AI21 | Jamba (Mamba + Transformer) | ハイブリッド長文 |
| Reka | Reka Core / Flash | マルチモーダル |
| Perplexity | Sonar | Web 検索統合 |

---

## ② オープンウェイト LLM

重みが公開され、DL して自前 GPU / ローカルで動かせるモデル。ライセンスは Apache-2.0 系と独自ライセンス（利用制限あり）が混在するので要確認。

### Meta — Llama

| モデル | サイズ | 備考 |
| --- | --- | --- |
| Llama 4 (Scout / Maverick) | MoE | 最新世代・MoE 構成 |
| Llama 3.3 | 70B | 高性能・実用の定番 |
| Llama 3.2 | 1B / 3B / 11B / 90B | 小型＋Vision |
| Llama 3.1 | 8B / 70B / 405B | 長コンテキスト 128K |

### Alibaba — Qwen

| モデル | サイズ | 備考 |
| --- | --- | --- |
| Qwen3 | 0.6B〜235B (MoE 含む) | 多言語・広レンジ。ローカルの主力 |
| Qwen2.5-Coder | 0.5B〜32B | コーディング特化 |
| Qwen2.5-VL | 3B〜72B | マルチモーダル（Vision） |
| QwQ | 32B | 推論特化 |

### DeepSeek

| モデル | サイズ | 備考 |
| --- | --- | --- |
| DeepSeek-V3 | 671B (MoE, 37B active) | 高性能・低コスト |
| DeepSeek-R1 | 671B / distill 1.5B〜70B | 推論特化。蒸留版はローカル可 |

### Mistral AI

| モデル | サイズ | 備考 |
| --- | --- | --- |
| Mistral Large | ~123B | 最上位 |
| Mistral Small 3 | 24B | 実用バランス |
| Mixtral | 8x7B / 8x22B (MoE) | 混合エキスパート |
| Ministral | 3B / 8B | エッジ向け |
| Codestral | 22B | コーディング特化 |

### Google — Gemma（オープンウェイト）

| モデル | サイズ | 備考 |
| --- | --- | --- |
| Gemma 3 | 1B / 4B / 12B / 27B | マルチモーダル対応 |
| Gemma 2 | 2B / 9B / 27B | 前世代 |
| CodeGemma | 2B / 7B | コーディング |
| PaliGemma | 3B | Vision-Language |

### その他オープンウェイト

| 提供 | モデル | 備考 |
| --- | --- | --- |
| Microsoft | Phi-4, Phi-4-mini | 小型高性能（後述の SLM 参照） |
| Cohere | Command R7B / Aya | 多言語 Aya |
| xAI | Grok-1 (314B MoE) | 重み公開版 |
| TII | Falcon 3, Falcon Mamba | Mamba 系あり |
| IBM | Granite 3 | 企業向け・コード |
| Nous / Teknium | Hermes 系 | Llama/Qwen ファインチューン |
| Allen AI | OLMo 2 | 完全オープン（データも公開） |
| 01.AI | Yi 1.5 | 多言語 |
| Databricks | DBRX (132B MoE) | 企業向け |

---

## ③ ローカル SLM（小規模言語モデル）

数M〜十数B パラメータで、ノート PC・スマホ・エッジ機器でも動く小型モデル。量子化（GGUF Q4 など）で数 GB に収まる。

| モデル | サイズ | 提供 | 備考 |
| --- | --- | --- | --- |
| Phi-4-mini | 3.8B | Microsoft | 高い推論性能／サイズ比 |
| Phi-4 | 14B | Microsoft | SLM 上限級 |
| Gemma 3 1B / 270M | 0.27B / 1B | Google | 超軽量 |
| Qwen3 0.6B / 1.7B / 4B | 0.6–4B | Alibaba | 多言語・小型主力 |
| Llama 3.2 1B / 3B | 1–3B | Meta | エッジ・モバイル |
| SmolLM2 | 135M / 360M / 1.7B | Hugging Face | 完全オープン超小型 |
| SmolVLM | 256M / 500M / 2.2B | Hugging Face | 小型 Vision |
| TinyLlama | 1.1B | コミュニティ | 学習用途の定番 |
| Ministral 3B | 3B | Mistral | エッジ最適化 |
| DeepSeek-R1-Distill-Qwen 1.5B | 1.5B | DeepSeek | 小型推論 |
| Danube3 | 500M / 4B | H2O.ai | モバイル向け |

### 量子化とメモリの目安

| 量子化 | 7B モデルの概算 VRAM/RAM | 用途 |
| --- | --- | --- |
| FP16 (無量子化) | ~14 GB | 品質最優先 |
| Q8_0 | ~8 GB | ほぼ無劣化 |
| Q4_K_M | ~4.5 GB | 実用の定番バランス |
| Q2_K | ~3 GB | 極限まで軽量化（品質低下） |

- 目安: 「モデルの B 数 x 0.6〜0.7 GB」程度が Q4 量子化時の必要メモリ。
- スマホ（8GB RAM 級）でも 3B の Q4 なら動く。

---

## ④ ローカル実行ランタイム / ツール

②③のモデルを手元で動かす基盤。

| ツール | 種別 | 特徴 |
| --- | --- | --- |
| Ollama | CLI / サーバ | 最も手軽。`ollama run qwen3` で即実行。Modelfile 管理 |
| llama.cpp | 推論エンジン | GGUF 形式の本家。CPU/GPU/Metal 対応。軽量 C++ |
| LM Studio | GUI アプリ | デスクトップ GUI。モデル検索〜チャットまで一体 |
| vLLM | 推論サーバ | 高スループット。PagedAttention。本番サービス向け |
| llamafile | 単一実行ファイル | モデル＋ランタイムを1ファイルに同梱 |
| text-generation-webui | GUI | 拡張豊富な Web UI（oobabooga） |
| GPT4All | GUI | オフライン・プライバシー重視 |
| MLX / mlx-lm | フレームワーク | Apple Silicon 最適化 |
| TensorRT-LLM | 推論エンジン | NVIDIA GPU 最適化 |
| llama-cpp-python | バインディング | Python から llama.cpp を利用 |

### フォーマット

| 形式 | 用途 |
| --- | --- |
| GGUF | llama.cpp / Ollama / LM Studio の標準量子化形式 |
| Safetensors | Hugging Face の重み標準形式（非量子化） |
| GPTQ / AWQ | GPU 向け量子化（vLLM 等） |
| MLX | Apple Silicon 向け |

### このリポジトリでのローカル AI

- `[Ollama](ollama/)` — `~/working/ollama` へ切り出すブートストラップ
- `[Whisper](whisper/)` — 音声書き起こし（STT）

---

## 補足: LLM 以外の主要モデル種別

LLM と併用される、テキスト以外のモデルも整理しておく。

| 種別 | 代表 | 用途 |
| --- | --- | --- |
| 音声認識 (STT) | Whisper, Distil-Whisper | 音声->テキスト |
| 音声合成 (TTS) | Kokoro, Piper, XTTS | テキスト->音声 |
| 画像生成 | Stable Diffusion, FLUX | テキスト->画像 |
| 埋め込み (Embedding) | nomic-embed, bge, Qwen3-Embedding | RAG・検索 |
| 再ランキング | bge-reranker, Qwen3-Reranker | 検索精度向上 |
| Vision-Language | LLaVA, Qwen-VL, Gemma 3 | 画像＋テキスト理解 |

---

## モデル選びの指針

| 目的 | 推奨 |
| --- | --- |
| 最高品質（API 可） | Claude Fable 5 / Opus 4.8, GPT-5, Gemini 2.5 Pro |
| コスパ良い API | Claude Sonnet 5 / Haiku 4.5, Gemini Flash |
| ローカル・高性能（GPU あり） | Qwen3 32B, Llama 3.3 70B, DeepSeek-V3 |
| ローカル・軽量（CPU / ノート PC） | Qwen3 4B, Gemma 3 4B, Phi-4-mini (Q4) |
| モバイル / エッジ | Llama 3.2 1B/3B, Gemma 3 1B, SmolLM2 |
| コーディング | Qwen2.5-Coder, Codestral, Claude Sonnet 5 |
| 推論特化 | DeepSeek-R1, QwQ, o3, Claude（adaptive thinking） |

ルールベース

コーパスベースMT

ニューラル機械学習

llm

BLEU値20~30

訓練/

入力文を翻訳

比較

NMT

EBMT NICT 開発

訓練/重複

「Adapt and EMBT」が最良

NICT と日本の金融庁が開発した。

東芝デジタルソリューションズ株式会社

凸版印刷 

# NMT と LLM

LLM はコストがかかる！LLM は遅い！

現在、研究者は主に LLM を研究している。

影浦教授

能力を与える 

Meta-Llama-3-70B

LLM が使える 

ハルシネーション

RAG

日本特許翻訳npat

自動ポストエディット

LLM

NMT(NICT-Tokkyo-NT)

NMT の問題点

専門用語の誤り（ファインチューニングで解決可能）

未知語

役抜け原文aymari

- 原文誤り
- インラインタグ
- セグメントを越えた文脈を考慮して翻訳できない
- 文体を扱えない

LLM: 知能を持つ

1. 指示を理解する
2. 帰納できる
3. 翻訳できる

NMT の知能は翻訳しかできず、汎用的な能力を持たない。

自動ポストエディット

LLM のファインチューニングにより、ドメイン適応型 MT が可能になる。

ファインチューニングとは何か。

モデルの性能を向上させること。

バッチサイズ

1. データ準備
    1. タスク固有のデータセットの収集
    2. データのクリーニングと前処理
    3. 
2. モデルの選択
    1. 事前学習モデルの
3. ハイパーパラメータの設定
4. 学習プロセス
5. 評価と反復

`![image.jpg](../../images/image.jpg)`

ファジーマッチ

フューショット

In

MMLU評価に半日かかる。80%で人間専門家なみ

自動ポストエディット

- LLM の将来
    
    LLM を用いたドメイン適応型 MT
    
    新しいモデル
    
    組み合わせ
    
    複数のセグメントを一度に翻訳できる
    
    インラインタグを正確に翻訳する

名前,タグ
タグ: https://www.rae.es/banco-de-datos/corpes-xxi
,https://www.rae.es/banco-de-datos/corpes-xxi
,https://www.rae.es/banco-de-datos/crea
,

タグ: https://www.rae.es/banco-de-datos/crea

名前,タグ
,https://www.rae.es/banco-de-datos/corpes-xxi
,https://www.rae.es/banco-de-datos/crea
,

# 教師なし学習

# 教師あり学習

- コンテンツの種類による分類
    
    音声
    
    音楽
    
    言語
    
    画像
    

# 基礎

- 用語
    
    > `input` と `output` の呼び方は多数ある
    
    |  | 入力 | 出力 |
    | --- | --- | --- |
    | 入力または出力 | 入力変数 | 出力変数 |
    | 説明 | 説明変数 | 被説明変数 |
    | 依存関係 | 独立変数 | 従属変数 |
    | 事例 | 訓練データ | 教師データ |
- 機械学習一般で、各入力データが持つfeatureに着目し、それらをVectorの各次元に対応させる方法。

入力データは、要素が実数値であるベクトル $\boldsymbol{x}=\mathbb{R}^{d}(d\textrm{ is size of the vector})$ の形で用いられる。

入力データの特徴量は、ベクトルの各次元に対応する。

- 重みベクトル（写像）
    
    

>  教師あり学習では、回帰と分類が行われる。

# 回帰

> 出力は量的である
> 

# 分類

> 出力は質的である。例えば、クラス、カテゴリー、ラベル
> 
> 
> 関係$f:x\longmapsto y$を学習する
> 

### 非構造予測

Inputを、実数が要素のベクトルで表現する。特徴量表現

1. 二値
    
    特徴ベクトルと重みベクトルの積の正例(Positive example, y=1と分類される)・負例(Negative example, y=0と分類される)で二つに分ける。
    
    
2. 多クラス

### 構造予測

## 訓練データ（教師データ）: 事例の集合

$$
\textrm{MSE}=\frac{1}{n}\sum^{n}_{1}(y_{i}-\hat{y_{i}})^{2}=\frac{1}{n}
$$

事例: 入力と出力の組

$x^{(n)}$ は入力、$y^{(n)}$ は出力である

$$
\mathbb{D}=\{(x^{(1)},y^{(1)}),(x^{(2)},y^{(2)}),...,(x^{(n)},y^{(n)})\}
$$

# 学習の過程

1. Train, Validation, Testの三つにデータを分ける。
2. モデル構築
3. ハイパーパラメータ設定
4. モデル学習
    1. 順伝播
    2. 逆伝播

[【2022年版】自然言語処理・NLP おすすめ書籍 10 選](https://blog.kikagaku.co.jp/book-nlp)

[自然言語処理とチャットボット: AIによる文章生成と会話エンジン開発](https://youtube.com/playlist?list=PLcd5jOpoEDGDFoGndHM1EMYYjQdwDM-JN)





- ロジスティック回帰
    - ロジスティック回帰モデル
        
        $\bm{x}$が$\hat{y}=1$として分類される確率を求める関数。
        
        パラメータは

パープレキシティ
パーセプトロン

# NLP、コーパス



NLP

- ① 入力
    - ①-a 単語
        - ①-a-(i) 素性関数
            - (ii) 単語文脈行列、fastText 行列
            - (iii) (ii) → SVD
            - (iv) word2vec
                1. CBoW
                2. Skip-Gram
                - → 負例サンプリング
    - ①-b 句
        - ①-b-(i)
            - (ii)
            - (iii) RNN
            - (iv) bRNN
            - (v) 双方向RNN
            - (vi) 多層RNN
            - (vii) 平均プーリング
            - (viii) 最大プーリング
            - (ix) LSTM
            - (x) GRU
            - (xi) CNN
- ② モデル
    - ②-a 言語モデル
        - ②-a-(i) n-gram 言語モデル
        - (ii) ニューラル言語モデル
            - 自然さ判定
            - テキスト生成
            - 事前学習済み
- （出力）




- 単語のベクトル表現
    - 素性関数
    - 単語文脈行列（分布仮説基づき）
        - PMI
            
            自己相互情報量
            
            情報理論に於いて
            
    - 特異値分解で次元圧縮
    - Word2Vec
        
        ニューラルネットワークを使った学習
        
    - 単語ベクトルの応用
        - 単語の類似度
        - アナロジー
            
            パリ-フランス+イタリア=ローマ
            
    - 未知語（語彙目録にない新語）への対応、Subwordに注目するFastText


# 「文生成は、文理解の逆プロセスを辿ればいい」

# 「自然言語理解では関心が払われない問題に取り組まなければならない」

# 言語の科学：数理科学

```mermaid
graph TD
  P[Communicative intention]
  P -->|"Sentence generator(事実関係の集合)"| M
  M["Sentence which is<br>grammatically correct, with proper words"]
```

- 文からテクストへ
    
    文生成: あらゆる自然言語生成システムの基本となる構成要素。
    
    ### 自然言語生成の中心的な問題
    
    これがわかれば、文生成が満たすべき要件も自然に見えてくる。

各言語版のWikipediaで「自然言語処理」の説明各言語のWikipediaの“NaturalLanguageProcessing”の記事の冒頭をChatGPTで日本語で翻訳してもらいました。


英語 自然言語処理（NLP）は、コンピュータサイエンスと情報検索の学際的な分野です。主に、コンピュータが人間の言語をサポートし操作する能力を持つことを目指しています。自然言語データセット（テキストコーパスや音声コーパスなど）を処理するには、ルールベースまたは確率的（つまり、統計的および最近ではニューラルネットワークベースの）機械学習アプローチを使用します。目標は、文書の内容を「理解」し、その中の言語の文脈的なニュアンスを把握できるコンピュータを作ることです。この目的のために、自然言語処理は理論言語学のアイデアを借りることがよくあります。この技術により、文書に含まれる情報や洞察を正確に抽出し、文書自体を分類・整理することができます。自然言語処理における課題は、しばしば音声認識、自然言語理解、および自然言語生成に関わります。 ヘブライ語 自然言語処理（ヘブライ語עיבודשפהטבעית,英語NaturalLanguageProcessingNLP）は、人工知能と言語学のサブフィールドです。自然言語の処理と操作、そして自然言語の理解に関連する問題を扱い、コンピュータが人間の言語で話されたり書かれたりした内容を「理解」できるようにすることを目的としています。自然言語処理は計算言語学の分野と関連しており、これらの用語は区別なく使われることがあります。ここでは、自然言語処理を人間の言語を扱うコンピュータアプリケーションの開発という実践的な分野として扱います。「計算言語学」という用語は、人間の言語研究におけるコンピュータサイエンスのアイデアを統合する理論的な側面を扱います。ペルシャ語 自然言語処理は、コンピュータサイエンスと人工知能の重要なサブフィールドの一つであり、コンピュータと人間の（自然）言語の間の相互作用に取り組んでいます。したがって、自然言語処理は人間とコンピュータのコミュニケーションに焦点を当てています。この分野の主な課題は、自然言語の理解と、自然な人間の言語で表現された概念を理解し取り込むプロセスを機械化することです。より具体的に言えば、自然言語処理とは、音声言語と書記言語を処理するためにコンピュータを使用することを指します。つまり、コンピュータが自然な言語の形式と構造で生成された話し言葉や書き言葉を分析し理解するか、またはそれを生成できるようにすることを意味します。これにより、言語の翻訳を行ったり、ウェブページや書き情報のデータベースから質問に答えたり、デバイスと会話して相談したりすることが可能になります。これらは自然言語処理の多様な応用例の一部に過ぎません。オンラインの自動応答アシスタントがウェブページでカスタマーサービスを提供することは、自然言語処理が主要な部分を占めるアプリケーションの一例です。自然言語処理の主な目的は、コンピュータサイエンスに存在するアルゴリズムとデータ構造を用いて、言語の計算理論を作成することです。この目標を達成するためには、言語に関する広範な知識が必要であり、コンピュータサイエンスの研究者だけでなく、言語学者の知識も必要とされます。言語情報を処理することで、自然言語を扱うための統計情報を抽出することができます。自然言語処理の応用は大きく分けて、書き言葉の応用と話し言葉の応用に分けられます。書き言葉の応用例としては、特定の情報をテキストから抽出すること、テキストを他の言語に翻訳すること、またはデータベース内の特定の文書（例えば、図書館内の関連書籍）を見つけることが挙げられます。話し言葉の自然言語処理の応用例としては、人間とコンピュータの質問応答システム、電話を通じた自動カスタマーサービス、学習者への教育システム、または音声による制御システムがあります。近年、この分野の研究は多くの科学者の注目を集め、多くの研究が行われています。ロシア語 自然言語処理（NaturalLanguageProcessing,NLP）は、人工知能と数理言語学の一般的な分野です。これは、自然言語のテキストのコンピュータ解析と合成の問題を研究します。人工知能に関連して、解析は言語の理解を意味し、合成は文法的に正しいテキストの生成を意味します。F280418B3A8A41E992B21FF33A9A1B84F280418B3A8A41E992B21FF33A9A1B84中国語A8DE2CA44322451EAA61315FB38864C3A8DE2CA44322451EAA61315FB38864C3自然言語処理（英語NaturalLanguageProcessing、略してNLP）は、人工知能と言語学の分野の一部です。この分野では、自然言語の処理と利用について研究しています。自然言語処理には、認知、理解、生成など多くの側面とステップが含まれます。自然言語の認知と理解は、コンピュータが入力された言語を有意味な記号と関係に変換し、目的に応じて処理することを意味します。自然言語生成システムは、コンピュータのデータを自然言語に変換するものです。自然言語処理では、言語能力と言語応用を表すモデルを開発し、言語モデルを実現して改善するための計算フレームワークを構築し、そのモデルに基づいてさまざまな実用システムを設計し、これらのシステムの評価技術を探求します。41C60C112DFA44FA9D16B3E9A9B88AC041C60C112DFA44FA9D16B3E9A9B88AC0韓国語1CE5C0DAB4E94AB9A2C97158877452FF1CE5C0DAB4E94AB9A2C97158877452FF自然語処理（NLP）または自然言語処理は、人間の言語現象をコンピュータなどの機械を使用して記述し、実装するための人工知能の主要な分野の一つです。自然言語はコンピュータが理解するためにプログラミング言語で処理する必要があり、コンピュータが自然言語を認識または生成できるようにすることが自然言語処理です。自然言語処理は、言語そのものを研究する言語学や言語現象の内的構造を探求する言語認知科学と深く関連しています。実装のために、数学的・統計的ツールを多く活用し、特に機械学習ツールを多く使用する代表的な分野です。情報検索、QAシステム、文書の自動分類、新聞記事のクラスタリング、対話型エージェントなど、さまざまな応用が行われています。Wikipedia



# AI


[AI、機械学習、深層学習の違いとは？ | NVIDIA Blog](https://blogs.nvidia.com/blog/whats-difference-artificial-intelligence-machine-learning-deep-learning-ai/)

`![Untitled](../../images/untitled.png)`

# 機械学習

```mermaid
graph TD
  Machine_Learning --> Vectorize_the_input_data
  Vectorize_the_input_data --> Feature_engineering  
```





サイドバーを開くAIの種類の一覧

ルールベースシステム（1960年代-1980年代） - 人間がルールを決め、それに基づいて推論を行うシステム。初期のAIの代表的な手法である。

専門家システム（1970年代-1990年代） - 特定の分野の知識を持つ人間（専門家）が知識を提供し、それをもとに推論を行うシステム。医療や法律などの分野で活躍した。

機械学習（1980年代-現在） - データからパターンを学習し、そのパターンをもとに予測や判断を行う。教師あり学習、教師なし学習、強化学習などがある。

ニューラルネットワーク（1980年代-現在） - 生物の神経細胞の仕組みを模倣して構築されたネットワークで、画像認識や音声認識などの分野で高い精度を示す。

遺伝的アルゴリズム（1980年代-現在） - 進化論的なアプローチを用いて、最適な解を求める手法。最適化問題や設計問題などで利用される。

エキスパートシステム（1980年代-現在） - 専門家の知識をルールベースシステムで表現し、それに基づいて推論を行うシステム。専門家システムと類似するが、より汎用的なシステムとなっている。

エージェントシステム（1990年代-現在） - 自律的に行動し、環境と相互作用するシステム。マルチエージェントシステムなども存在する。

知識表現（1990年代-現在） - ルールやファジィロジックなど、知識を表現するための方法を研究する分野。推論エンジンや知識ベースの構築などに応用される。

自然言語処理（1990年代-現在） - 自然言語の理解や生成を行う技術。機械翻訳や質問応答システムなどのアプリケーションで活躍している。

意思決定支援システム（1990年代-現在） - 意思決定に必要な情報を収集し、分析・評価するシステム。マルチクライテリア意思決定や専門家意見の統合などが研究されている。

感情推定・分析（2000年代-現在） - テキストや音声などから人の感情を推定・分析する技術。SNSの監視やコールセンターの自動応答などで利用される。

ロボット技術（2000年代-現在） - AIとロボット技術を組み合わせた研究が進んでおり、工場や倉庫などでの自動化や介護ロボットなどの開発が進んでいる。

深層学習（2010年代-現在） - 大規模なデータセットを用いて多層のニューラルネットワークを学習させる技術。画像認識や音声認識などの分野で高い精度を示す。

機械読解（2010年代-現在） - 質問と回答のペアを学習し、テキストから回答を生成する技術。自然言語処理の一分野であり、質問応答システムや文書検索エンジンなどに応用される。

自己学習型システム（2010年代-現在） - データを自己で収集し、学習するシステム。教師なし学習や強化学習などの手法が利用され、画像認識やゲームのプレイなどで高い成果を上げている。

グラフィカルモデル（2010年代-現在） - データ間の因果関係を表現するグラフ構造を用いたモデル。ベイジアンネットワークや因果推論などが研究されている。

生成モデル（2010年代-現在） - データを生成するモデル。Generative Adversarial Networks（GAN）やVariational Autoencoders（VAE）などが研究されている。画像生成や音声合成などのアプリケーションに応用される。

AIエシックス（2010年代-現在） - AIによる社会的影響や倫理的問題に対する研究が進んでおり、AI倫理やデータプライバシーなどが議論されている。これらの種類以外にも、常に新しいAIの技術や応用が研究されています。近年では、COVID-19のパンデミックの影響によって、AIの医療分野での応用が加速しています。また、量子コンピュータを用いたAIの研究も進んでおり、さらなる飛躍が期待されています

自然言語処理（NLP）の発展に伴い、様々なNLPソフトウェアが開発されてきました。以下に、GPTに至るまでの主要なNLPソフトウェアを時系列順に列挙します。

ELIZA（1966年）- コンピュータとの自然な対話を実現することを目的とした、初のチャットボット。

SHRDLU（1972年）- ロボットとの自然な対話を可能にすることを目的として開発された、自然言語処理の先駆的なシステム。

XCON（1980年代）- エキスパートシステムの一つで、自然言語を使用してユーザーと対話し、問題解決のためのアドバイスを提供する。

WordNet（1985年）- 単語の意味と関係性を体系的に整理した英語の辞書。自然言語処理の分野で広く用いられる。

FUF/SURGE（1980年代-1990年代）- 自然言語の解析・生成を行うシステム。フレームベースの処理を用い、当時の自然言語処理の主流であった規則ベースの手法とは異なるアプローチをとった。

ハプニング（1990年代）- パターンマッチングや手作業で作成した辞書を用いて、音声認識や対話を行うシステム。家庭用の対話型ロボット「ピーピー」に搭載された。

ノーリツのヒーター制御システム（1995年）- 音声入力による家電の制御を実現した、初の商用音声認識システム。

MeCab（2000年代）- 日本語の形態素解析エンジン。オープンソースで開発され、広く利用されている。

Google翻訳（2006年）- 機械学習を用いた翻訳エンジン。ニューラルネットワークを採用することで、従来の統計ベースの手法より高い精度を実現した。

Siri（2011年）- Appleが開発した、音声認識と自然言語処理を組み合わせた音声アシスタント。人工知能の発展に大きな影響を与え

Watson（2011年

IBMが開発した、自然言語処理と人工知能を組み合わせたシステム。クイズ番組Jeopardy!で人間のトッププレイヤーに勝利するなどの実績を残した。

BERT（2018年）- Googleが開発した、自然言語処理のタスクにおいて最高水準の精度を誇るニューラルネットワークモデル。言語モデルのプレトレーニングにより、膨大なデータから学習することで高い性能を実現した。

GPT-2（2019年）- OpenAIが開発した、自然言語生成タスクにおいて最高水準の性能を誇るニューラルネットワークモデル。1.5億個のパラメータを持ち、人間に近い文章を生成することができる。

GPT-3（2020年）- OpenAIが開発した、GPT-2よりもさらに大きな規模のニューラルネットワークモデル。1.75兆個のパラメータを持ち、様々な自然言語処理タスクにおいて高い性能を発揮する。一部の専門家からは、AI史上最も重要な発展の一つとされる。


# AI モデル

- ollama
- qwen

2026 年リリース一覧（[https://fazm.ai/t/latest-open-source-llm-releases-2026](https://fazm.ai/t/latest-open-source-llm-releases-2026)）、Morph: 最良のオープンソース LLM（[https://www.morphllm.com/best-open-source-llm](https://www.morphllm.com/best-open-source-llm)）、d-central セルフホストガイド（[https://d-central.tech/best-local-llm-2026-pleb-open-weight-model-guide/](https://d-central.tech/best-local-llm-2026-pleb-open-weight-model-guide/)）、daily.dev ローカル LLM（[https://daily.dev/blog/best-local-llm-models-run/](https://daily.dev/blog/best-local-llm-models-run/)）


2026 年リリース一覧（[https://fazm.ai/t/latest-open-source-llm-releases-2026](https://fazm.ai/t/latest-open-source-llm-releases-2026)）、Morph: 最良のオープンソース LLM（[https://www.morphllm.com/best-open-source-llm](https://www.morphllm.com/best-open-source-llm)）、d-central セルフホストガイド（[https://d-central.tech/best-local-llm-2026-pleb-open-weight-model-guide/](https://d-central.tech/best-local-llm-2026-pleb-open-weight-model-guide/)）、daily.dev ローカル LLM（[https://daily.dev/blog/best-local-llm-models-run/](https://daily.dev/blog/best-local-llm-models-run/)）


最先端のオープンウェイト（サーバ級: 100 GB 以上のメモリ、または大型の Mac Studio 上で強く量子化）:

- GLM-5 / GLM-5.2（`[Z.ai](http://z.ai/)`）— 現時点でコーディングとエージェント的作業において最強のオープンモデル。GLM-5 は SWE-bench Verified で ~77.8% を記録し、5.2（2026 年 6 月）はコーディングおよびエージェント系ベンチマーク全般でオープンウェイトのリーダーボードの首位に立つ。
- DeepSeek V4（2026 年 4 月、MIT）— 1.6T と 284B のサイズの MoE。DeepSeek R1 は依然として高度な数学的推論で首位。
- Kimi K2.6 / K2.7 Code（Moonshot、総計 1T / アクティブ 32B）— K2.7 Code は 6 月リリースで、コーディングエージェントに真正面から狙いを定めたもの。
- Qwen3-Coder-480B（Apache 2.0）— SWE-bench Verified で ~69.6%。エージェント型コーディングの定番の選択肢。
- MiniMax M3（2026 年 6 月）— 1M トークンのコンテキストとネイティブなマルチモーダル対応を備えた最先端のコーディング性能。
- Qwen 3 235B-A22B / Qwen 3.5 — オープンモデルで最強の推論・数学性能（GPQA、AIME）。

ワークステーション級（16–48 GB VRAM）— 今回の用途に現実的な層:

- Qwen3-Coder-30B-A3B — ローカルでのエージェント型コーディングでは依然として最適なバランス。MoE のため高速で、ツール呼び出しも堅実。Claude Code をローカルで動かすなら一番のおすすめ。
- Devstral（Mistral）— エージェント型ソフトウェアエンジニアリング専用に設計: 複数ファイルの編集、コードベースの探索、ツール使用。
- GPT-OSS 20B/120B（OpenAI）— 強力な汎用モデル。20B は 16 GB に収まる。
- Gemma 4 27B（Apache 2.0）— 汎用・マルチモーダルともに優秀。量子化時は ~16 GB VRAM。
- GLM-4.5-Air — 載せられるなら、エージェントとしての挙動は良好。

控えめなハードウェア（8–16 GB）:

- Qwen3 8B — 8 GB の GPU で最良のオールラウンダーと広く見なされている。
- Gemma 4 12B — 16 GB の RAM で動作し、マルチモーダル性能も良好。
- Phi-4 14B / Phi-4-mini — 非力なハードウェアで最も手軽な入門。

## Claude Code
```sh
~/.config/Claude/config.json
```
## Cursor
## Codex
## Gemini

# AI

## 概要

| | |
| --- | --- |
| 1957~1974 | 実はAI研究がとても盛んだった。 |
| 1980s | ディープラーニングやエキスパートシステムが開発される。 |
| 1990~2010 | 安定成長期（？） |
| 2010~ | 革新 |

### ~1949 不可能

そもそもコンピュータがコマンドを記憶することができない、まして実行することもできなかった。それに、コンピュータが高すぎた。

[Colossus | イギリスの暗号解読コンピュータ](https://www.britannica.com/technology/Colossus-computer)

### 1957~1974 AI研究の興隆

1956年、史上初のAIと言われるLogic TheoristがResearch and Development (RAND)によってDSRPAIで展示された。NewellとSimonのGeneral Problem SolverやJoseph WeizenbaumのELIZAが登場した。そして、コンピュータがハード面で非常に発達した。政府系の組織がthe Defense Advanced Research Projects Agency (DARPA)。

### 1974~1984 AI研究の衰退期

### 1984~ AI研究の熱が再び

>  アルゴリズム系の道具立ての拡大や投資の増加による。

Deep learningはこのブームの時に既に生まれていた。Expert systems（ある専門分野の知識を完全に学習させ、素人が質問したら答えてくれる）等も開発された。

日本政府はこれに非常に投資した。それも、その事実がわざわざハーバードのレポートにかなりの尺が取って書かれていた。1982年から1990年までに約40億ドル投資した。この時、短期的には目立った技術革新は起きなかったが、本記事では「it could be argued that the indirect effects of the FGCP inspired a talented young generation of engineers and scientists（FGCPの間接的な効果が工学・科学の才能ある若い世代をやる気にさせたと言えよう）」とこの投資を評価している。

そんな日本の投資が直接的なリターンを出せなくなってくるにつれ、この熱も冷めてしまった。

### 1990~2000

政府の投資や世間的な注目度さえ低かったが、この時期にも安定したAIの研究・開発が進んでいた。世界的チェス名人がIBMのチェスコンピュータに負けたり、speech recognition software, developed by Dragon SystemsがWindowsで使えるようになったり、表情を感じ取って表情を顔で表したりできるようになったりした。

# 結論・感想

- イノベーションは連鎖する
- 投資大事
- 使いやすさが大事

# 参考文献

[人工知能の歴史 - Science in the News](https://sitn.hms.harvard.edu/flash/2017/history-artificial-intelligence/)

`[](https://courses.cs.washington.edu/courses/csep590/06au/projects/history-ai.pdf)`

### (以下)まだ読めてないけど後で読みたい

[AI の歴史: 人工知能（インフォグラフィック）](https://www.livescience.com/47544-history-of-a-i-artificial-intelligence-infographic.html)

## 仕組み

### 生成 AI は思慮深いテキスト生成を可能にする

- **生成 AI による発話の例**:
    - 自然言語理解
    - 文脈に基づく文生成
    - 正確な応答のためのデータフィルタリング

### 生成 AI の3つの要点

1. **深層学習モデル**: 高度なニューラルネットワークを使用する。
2. **GPU の活用**: 高性能なグラフィックス処理装置。
3. **大規模な訓練データ**: モデルの訓練のための膨大なデータセット。
- **主な課題**:
    - データの品質と多様性
    - 偏りのない出力の確保
    - AI 利用における倫理基準の維持

### 働き方の変化

- **AI の潜在的な影響**:
    - 業務の自動化
    - 効率の向上
    - AI が定型業務を引き受けることで、人間は創造的な仕事に集中できる
- **予測**:
    - さまざまな職種における AI の役割
    - 人間の役割は、より分析的で意思決定を担うものへ移行する

### Google の深層学習におけるブレークスルー

- **歴史的背景**:
    - Google の深層学習の進歩によって始まった第4次 AI ブーム。
    - ChatGPT などの LLM（大規模言語モデル）の開発。
- **AI の進化の年表**:
    - 1950 年代: 初期の AI 研究
    - 1980 年代: エキスパートシステムと初期の機械学習
    - 2010 年代: 深層学習とニューラルネットワーク

### 生成 AI の実用的な応用

- **業務効率化とカスタマーサポート**:
    - 顧客サービスの自動化
    - 業務運営の強化
    - AI 導入の実例
- **ビジネスモデル**:
    - 企業の運営と戦略への影響
    - さまざまな業界における AI 導入率を示す調査データ

### ユースケースと事例

- **業界別の応用**:
    - 医療: 診断と治療計画のための AI
    - 金融: 不正検知とリスク管理のための AI
    - 小売: 個別化された購買体験のための AI
- **分野別の AI 活用**:
    - **製造業**: 予知保全と工程の最適化
    - **教育**: AI による個別化学習
    - **公共サービス**: 行政効率の向上

### ホワイトカラーの仕事への影響

- **仕事の変容**:
    - 管理・戦略的な役割の重視
    - 定型的な事務作業の削減
    - 継続的な学習とスキル開発の重視

## AI モデル 2

>  言語モデル（系列変換モデル）は兎に角、生成確率を計算するだけ！
>
> 言語モデルはLM(N-gram LMとNeural LM)やSeq2seqに大分され、その中でも沢山ある。しかし結局は全て、$P(y_{t}|Y_{0:t-1})$をどうモデル化するかの違いである。

# 定式化

$$
P(\boldsymbol{Y})=P(y_{0})\prod ^{T+1}_{t=1}P(y_{t}|\boldsymbol{Y}_{0:t-1})\\{}\\P(y_{t}|Y_{0:t-1})
$$

$P(\boldsymbol{Y})=P(y_{0})\prod ^{T+1}_{t=1}P(y_{t}|\boldsymbol{Y}_{0:t-1})\\P(y_{t}|Y_{0:t-1})$の計算方法とモデル化の方法によってLMの特徴が決まる。

$\boldsymbol{Y}=(y_{1}, y_{2},..., y_{T})$

->精度が良い言語モデルは、$P(y_{t}|Y_{0:t-1})$を精度よくモデル化したもの。

1. N-gram LM

$P(y_{t}|Y_{0:t-1})\approx P(y_{t}|\boldsymbol{Y}_{t-n+1:t-1})$

1. 
- 評価
    
    
- 用途
    
    
    
    

## 言語モデルの一覧

- 1. 言語モデル
    
    >  テキストや単語が生成される確率をモデル化する
    
    
    ### ニューラル言語モデル
    
    
    
    
    ### 系列
    
    >  系列変換モデルは、言語モデルに「入力文」という条件が付いた条件付き言語モデルといえる。つまり、系列変換モデルは言語モデルから独立した何か特別なものではなく、言語モデルの延長線上にある。

---

# コーパス

# `Tagged` か `Raw` か

## タグ付きコーパス（注釈付きコーパス、ラベル付きコーパス）

## 生コーパス（注釈なしコーパス、ラベルなしコーパス）

---

# `Multilingual` か `Monolingual` か

### 多言語コーパス

翻訳コーパス

パラレルコーパス

---

# N-gram 言語モデル

$n$グラム言語モデルでは、コーパスに出現する全ての$n$グラムのデータを保持することになる。

->語彙サイズが$|\mathbb{V}|$の場合、$|\mathbb{V}|^{n}$通りの$n$グラムが要る。グラム数を増やすと、語彙データの数が指数関数的に増えてしまう。

->そのため、グラム数は固定する。

---

# Seq2seq モデル

（条件付き言語モデル）

## エンコーダ

入力文を読み込んで出力文を生成するのに必要な情報を作成する

入力文の各単語の単語ベクトルを受け取り、ネットワークにより合成する

Encoderの出力は$h_{i}$である。

$i$番目の単語に対応するベクトル$h_{i}$を並べたもの$H$

## デコーダ

1. $\boldsymbol{H}$ を得る
2. 文を生成する

## 注意機構

---

# 強化学習

教師あり：データ<->（この間だけ！）ラベル、正解率

強化学習：状態、行動、収益、全ての交流を学ぶ。

教師あり学習との共通点

教師あり学習との相違点

1. 状態・行動の次に「次の状態」がある。
    
    強化学習では、後ろが全部影響受ける。
    
    状態同士が相関する。（教師あり学習ではすべての状態が独立）
    
2. 収益がわかるまで時間差がある。

収益を最大化するために、状態に応じて行動を選択する。

$$
収益：報酬の合計\\g=\sum{r_{x}}
$$

ex) 動画サイト。利益：合計の試聴時間。報酬：一回の試聴時間。

ex) 将棋や囲碁。勝ったら１点、負けたらマイナス１点。そして数字を高める。

|  | 方策 | マルコフ決定過程 |
| --- | --- | --- |
|  | 制御可能 | 制御不能 |
|  | S->A | A->S |

状態に応じて行動変える

制御不能: 行動によって次の状態になる・報酬もらえる。

情報はデータで処理

一般化方策反復

試す、データ集める、学習する

行動によって報酬がもらえる

裏で牛耳る価値関数V.Q.

---

# 線形探索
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
# 二分木探索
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
# ハッシュ探索

## AI・自然言語処理

## AI、機械学習、深層学習の関係 (インフォグラフィック) (`ai.md`)

> 出典: `notes/images/ai.png`

入れ子状の3つの帯で、年代とともに範囲が狭まる3概念を示す。

| 概念 | 説明 | 年代の始まり |
| --- | --- | --- |
| 人工知能 | 初期の人工知能が熱狂を呼ぶ。 | 1950 年代 |
| 機械学習 | 機械学習が隆盛し始める。 | 1980 年代 |
| 深層学習 | 深層学習のブレークスルーが AI ブームを牽引する。 | 2010 年代 |

目盛り: 1950 年代 / 1960 年代 / 1970 年代 / 1980 年代 / 1990 年代 / 2000 年代 / 2010 年代

1950 年代の初期の楽観的な高揚以来、人工知能のより小さな部分集合（まず機械学習、次いで機械学習の部分集合である深層学習）が、ますます大きな変革をもたらしてきた。

## NLP 手書きノート: INPUT / MODEL / OUTPUT の整理 (`image-1717980038485-jpg4632277557726858901.md`)

> 出典: `notes/images/image-1717980038485-jpg4632277557726858901.jpg`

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

> 出典: `notes/images/meetings-screenshot-2024-06-28-at-18-19-50.png`

左の表は感情のラベルごとに絵文字を3つずつ並べたもの。

| ラベル | 絵文字 |
| --- | --- |
| 嬉しい | 笑顔 / 投げキス / ハートに囲まれた笑顔 |
| 悲しい | 泣き顔 / 目を閉じた苦い顔 / 舌を出した顔 |
| 興奮 | 大笑い / パーティー顔 / 投げキス |
| 体調不良 | 泣き顔 / 嘔吐する顔 / マスクの顔 |

右の説明

各絵文字の絵文字ベクトルは次のようになる: [嬉しい, 悲しい, 興奮, 体調不良]

- 投げキス = [1, 0, 1, 0]
- 泣き顔 = [0, 1, 0, 1]
- マスクの顔 = [0, 1, 0, 1]
- ....

## 講演スライド「付録: 用語の解説1」(LLM fine tuning) (`postedit.md`)

> 出典: `notes/images/postedit.jpg`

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
