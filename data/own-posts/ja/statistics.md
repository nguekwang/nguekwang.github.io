---
title: '統計: 記述統計・推測統計・確率 (画像の書き起こし)'
genre: math
---

## `descriptive-statistics.md`

### 今日学ぶ視覚化方法 (講義スライド)

> Source: `notes/images/Descriptive statistics_1000010545.png`

今日学ぶ視覚化方法

縦軸は尺度水準。

| 尺度水準 | 1変数のデータ | 2変数のデータ | 多変数のデータ |
| --- | --- | --- | --- |
| 質的 | 棒グラフ / パレート図 / 円グラフ / 帯グラフ | 積み上げ棒グラフ / 層別帯グラフ / モザイクプロット | モザイクプロット行列 |
| 量的 | 箱ひげ図 / ヒストグラム / バイオリンプロット / 折れ線グラフ | 散布図 | 散布図行列 |
| 量質混在 | (該当なし) | 層別箱ひげ図 / 層別ヒストグラム | 条件付散布図(質量量) / ヒートマップ(質質量) |


---

### 前回のまとめ (講義スライド 7)

> Source: `notes/images/Descriptive statistics_1000010592.png`

### 前回のまとめ

- 視覚化の種類

前回の視覚化一覧表(尺度水準 x 変数の数)の上に、吹き出しが重ねられている。表の見える範囲は以下。

| 尺度水準 | 1変数のデータ | 2変数のデータ | 多変数のデータ |
| --- | --- | --- | --- |
| 質的 | 棒グラフ / パレート図 / 円グラフ | 積み上げ棒グラフ / 層別帯グラフ | モザイクプロット行列 |
| 量質混在 | (吹き出しで隠れている) | (吹き出しで隠れている) | ヒートマップ(質質量) |

> 吹き出し: 視覚化は便利な一方で印象操作(恣意的な視覚化)が可能
>
> DDASH-L


---

### 恣意的な視覚化 (講義スライド 8)

> Source: `notes/images/Descriptive statistics_1000010593.png`

### 恣意的な視覚化

- 恣意的な視覚化とは
  - 使用しているデータ自体は正しいが、視覚的な技法等であえて誤解を与えるようなグラフ
- 恣意的な視覚化に騙されないために
  - 恣意的な視覚化について知り、恣意的な視覚化に騙されない、使わないようにする
- 本日学ぶ恣意的な視覚化
  - 0始まりでない棒グラフ
  - 2軸のグラフ
  - 角度を歪めた円グラフ
  - 3D棒グラフ
  - 歪んだメモリ

> DDASH-L


---

### 1変数、2変数、多変数とは (講義スライド 9)

> Source: `notes/images/Descriptive statistics_1000010552.png`

### 1変数、2変数、多変数とは

- 変数のデータ例
  - 1変数のデータ: 1つの対象に1つの値
    - 性別
  - 2変数のデータ: 1つの対象に2つの値
    - 性別と身長
  - 多変数のデータ: 1つの対象に複数の値
    - 性別と身長と体重と年齢と...

1変数のデータ例

| ID | 性別 |
| --- | --- |
| 1 | 女性 |
| 2 | 男性 |
| ... | ... |
| N | 女性 |

2変数のデータ例

| ID | 性別 | 身長(cm) |
| --- | --- | --- |
| 1 | 女性 | 165.2 |
| 2 | 男性 | 172.1 |
| ... | ... | ... |
| N | 女性 | 151.9 |

多変数のデータ例

| | | | | |
| --- | --- | --- | --- | --- |
| ID | 性別 | 身長(cm) | 体重(kg) | ... |
| 1 | 女性 | 165.2 | 58.6 | ... |
| 2 | 男性 | 172.1 | 62.3 | ... |
| ... | ... | ... | ... | ... |
| N | 女性 | 151.9 | 45.1 | ... |

> DDASH-L


---

### 0始まりでない棒グラフ (講義スライド 10)

> Source: `notes/images/Descriptive statistics_1000010594.png`

### 0始まりでない棒グラフ

- ソフトバンクの新商品説明会(2013年9月30日)で用いられたグラフ

左の図(説明会のグラフ): Android 各社販売1位モデル(8月度) パケット接続率 No.1

| 事業者・機種 | パケット接続率 |
| --- | --- |
| ソフトバンク AQUOS PHONE Xx 206SH | 97.5% |
| NTTドコモ Xperia A SO-04E | 96.7% |
| au AQUOS PHONE SERIE SHL22 | 96.0% |

> 出典表示(細字): 統計分析処理: 株式会社Agoop / 「防災速報」アプリ、ヤフーと「ラーメンチェッカー」アプリ(Agoop)を利用の他社のスマートフォンのデータを取得に分析。2013年8月度のAndroid携帯電話機種別 (GfK調べ)の機種で比較。

右の図(横軸を0から100%に直した同じデータ): 3社の棒はほぼ同じ長さになる。

- 一見すると大きな差がある印象
  - 軸の始まりを0からに直すと、ほとんど差はない印象
  - 実際の数値以上に大きな印象を与えている

> DDASH-L


---

### 2軸のグラフ (講義スライド 12)

> Source: `notes/images/Descriptive statistics_1000010595.png`

### 2軸のグラフ

- 日経新聞(2014年6月27日付)に掲載されたグラフ

左の図(掲載されたグラフ): 「低アルコール飲料は市場が順調に拡大」。ビール系飲料を右軸(500-600万キロリットル)、低アルコール飲料を左軸(60-80万キロリットル)にとり、2009年から13年まで描く。ビール系飲料はゆるやかに下降、低アルコール飲料は右肩上がりに見える。

右の図(軸を揃えた同じデータ): 縦軸を0-700万キロリットルの1軸に統一すると、ビール系飲料は600から540程度へ、低アルコール飲料は70前後でほぼ横ばい。

- 一見すると低アルコール飲料市場が拡大している印象
  - 横軸の単位を揃えるとほぼ横ばい
  - 棒グラフや折れ線グラフなどのグラフを複数組み合わせる際は注意

> DDASH-L


---

### 角度を歪めた円グラフ I (講義スライド 14)

> Source: `notes/images/Descriptive statistics_1000010596.png`
>
> 講義動画の再生画面を撮影したもの (13:59 / 52:33)。

### 角度を歪めた円グラフ I

- 角度を歪めた円グラフ
  - 某テレビ番組で登場した円グラフ

| 世代 | 人数 |
| --- | --- |
| 10-20代 | 97人 |
| 30代 | 78人 |
| 40代 | 78人 |
| 50代 | 94人 |

左は手前に傾けた3D円グラフ、右は傾きを直した平面の円グラフ。

- 一見すると10-20代が大きい印象(円グラフは角度の大小に意味あり)
  - グラフを傾けることで手前が大きく見える、傾きを直すと各世代ほぼ同じ印象
  - 歪ませていない通常の円グラフでも錯誤を起こしやすい(人間は角度の大小は認識しにくい)

> DDASH-L


---

### 角度を歪めた円グラフ II (講義スライド 16)

> Source: `notes/images/Descriptive statistics_1000010597.png`
>
> 講義動画の再生画面を撮影したもの (15:52 / 52:33)。

### 角度を歪めた円グラフ II

- 2022年5月18日「ひるおび」で登場した円グラフ

左の図(番組のパネル): 朝日新聞世論調査、Q: 安倍内閣を支持しますか。支持する33%(4月の調査から8ポイント下降)、支持しない47%(4月の調査から6ポイント上昇)。手前に傾けた3D円グラフ。

右の図(傾きを直した円グラフ): 支持する33% / 支持しない47% / その他20%。

- 支持しない率が大きい印象(円グラフは角度の大小に意味あり)
  - 角度を歪めている傾きを直すとその他が大きい印象
  - データの恣意的な操作の可能性

> DDASH-L


---

### 3D棒グラフ (講義スライド 18)

> Source: `notes/images/Descriptive statistics_1000010598.png`

### 3D棒グラフ

- ある予備校で掲載された棒グラフ(0始まりでない)

| 年 | 合格者数 |
| --- | --- |
| '14 | 670名 |
| '15 | 728名 |
| '16 | 742名 |
| '17 | 753名 |
| '18 | 725名 |
| '19 | 801名 |

左の図(掲載された3D棒グラフ): 「ついに800名突破!」「昨対 +76名 801名」の文字が重ねられ、奥行きを付けた赤い柱が右肩上がりに見える。

右の図(0始まりの通常の棒グラフ): 縦軸0-900人で、各年の棒は700前後に並ぶ。

> 出典: 東進ハイスクールWebサイト (https://www.toshin.com/jisseki/)

- 一見すると19年の合格者は大きく増えた印象
  - 通常の棒グラフに変換すると各年度あまり変わらない印象
  - 折れ線グラフを使うと差分が見えやすい

> DDASH-L


---

### 3D棒グラフ (講義スライド 19)

> Source: `notes/images/Descriptive statistics_1000010599.png`

### 3D棒グラフ

- ある予備校で掲載された棒グラフ(0始まりでない)

左の図: スライド18と同じデータ('14-'19の合格者数)を0始まりの折れ線グラフにしたもの。670から801へゆるやかに上昇する線。

右の図: 同じデータの棒グラフ。

> 出典: 東進ハイスクールWebサイト (https://www.toshin.com/jisseki/)

- 年度などの項目の推移を視覚化するには折れ線グラフが向いている

> DDASH-L


---

### 歪んだメモリ (講義スライド 21)

> Source: `notes/images/Descriptive statistics_1000010600.png`

### 歪んだメモリ

- NHKの選挙速報(2010年7月10日)で登場した折れ線グラフ

左の図(速報のパネル): 「内閣支持率 NHK世論調査」。平成21年9月の72%から平成22年5月の21%まで下降し、6月に61%へ跳ね上がったのち7月に41%。横軸は平成21年9月から平成22年7月までだが、6月-7月の区間だけ他の月と同じ幅で描かれている。パネル下部に議席数の帯: 民44 / 自51 / 公9 / 共3 / 社1 / 国0 / み9 / 無他0 / 残4。

右の図(軸のスケールを揃えた折れ線): 平成21年9月から平成22年5月までを黄色の背景、6月-7月を桃色の背景で区切り、6月-7月の区間が本来は短いことを示す。

- 一見すると菅政権の支持率は緩やかに低下している印象
  - ニュースの折れ線グラフ(右図)は平成22年の6月-7月が長い
  - 6月-7月の軸のスケールを直すと急激に支持率が低下していることがわかる
  - 軸の一部のスケールを変更したグラフに注意 (cf. 対数目盛)

> DDASH-L


---

### 恣意的な視覚化 まとめ (講義スライド 22)

> Source: `notes/images/Descriptive statistics_1000010601.png`

### 恣意的な視覚化

- まとめ
  - 適切でない視覚化は読み手に誤解を与える可能性がある
    - 恣意的な視覚化に印象を操作されないことが大切
  - いくつかの例を紹介した
    - 0始まりでない棒グラフ
    - 2軸のグラフ
    - 角度を歪めた円グラフ
    - 3D棒グラフ
    - 歪んだメモリ
  - 自分でグラフを作る時にも上の様な恣意的なグラフは作らない
- その他の留意事項
  - データ操作(削除)
  - ヒストグラムのビン幅の操作

> DDASH-L


---

### データの操作 (講義スライド 23)

> Source: `notes/images/Descriptive statistics_1000010602.png`

### データの操作

- 日本経済新聞に掲載されたグラフ
  - そもそも相関はなさそう...
  - 元のデータ(右図)と比較するとデータが消されている
    - 相関があるように見せるために都合の悪いデータを削除

左の図(掲載されたグラフ): 「欧州の地域別人口密度と出生率」(注)値は2012年。EU統計局データより作成。横軸は人口密度(平方キロメートルあたり人口)0-8,000、縦軸は出生率1.0-3.5。吹き出し「人口密度が高い地域は出生率も高いという緩やかな相関を示す」。

右の図(元データの散布図): 同じ軸だが、人口密度が低く出生率2.5-3.8の点群が残っている。左図ではこの点群が削除されている。

> DDASH-L


---

### 多変数 質的データの視覚化: モザイクプロット行列 (講義スライド 47)

> Source: `notes/images/Descriptive statistics_1000010546.png`

### 多変数 質的データの視覚化 モザイクプロット行列

- 多数の質的変数の組み合わせで、割合を面積で表したモザイクプロットを作成し、行列の形で並べたグラフ
  - メリット
    - 層別する構成と、層別した上での構成の組み合わせで割合を比較できる
  - デメリット・注意
    - 具体的な集計値は読み取れない
- 「複数の層別の組み合わせで構成比をみたい」ときはモザイクプロット行列

例のクロス集計表

| Age | | | Survived: Yes | Survived: No |
| --- | --- | --- | --- | --- |
| | Adult | Male | 338 | 1,329 |
| | Adult | Female | 316 | 109 |
| | Child | Male | 29 | 35 |
| | Child | Female | 28 | 17 |

> 右の図はモザイクプロットを3x3に並べた行列で、対角に性別の比・年齢の比・生死の比を置き、軸ラベルに Sex (Male / Female)、Age (Child / Adult)、Survived (No / Yes) が付く。
>
> スライド左下のクレジット: DDASH-L


---

### 多変数 質的データの視覚化: モザイクプロット行列 (講義スライド 47、再掲)

> Source: `notes/images/Descriptive statistics_1000010547.png`

`notes/images/Descriptive statistics_1000010546.png` と同じスライド47を撮り直したもの。本文は `descriptive-statistics-1000010546.md` を参照。


---

### 多変数 質的データの視覚化: モザイクプロット行列 (講義スライド 48)

> Source: `notes/images/Descriptive statistics_1000010548.png`

本文はスライド47 (`descriptive-statistics-1000010546.md`) と同一で、図の注目のさせ方だけが異なる。

### 多変数 質的データの視覚化 モザイクプロット行列

- 多数の質的変数の組み合わせで、割合を面積で表したモザイクプロットを作成し、行列の形で並べたグラフ
  - メリット
    - 層別する構成と、層別した上での構成の組み合わせで割合を比較できる
  - デメリット・注意
    - 具体的な集計値は読み取れない
- 「複数の層別の組み合わせで構成比をみたい」ときはモザイクプロット行列

| Age | | | Survived: Yes | Survived: No |
| --- | --- | --- | --- | --- |
| | Adult | Male | 338 | 1,329 |
| | Adult | Female | 316 | 109 |
| | Child | Male | 29 | 35 |
| | Child | Female | 28 | 17 |

> 図: スライド47では「性別の比」「年齢の比」「生死の比」の矢印が縦方向だったのに対し、このスライドでは横方向に引かれ、行方向の比較を示す。
>
> DDASH-L


---

### 多変数 質的データの視覚化: モザイクプロット行列 (講義スライド 49)

> Source: `notes/images/Descriptive statistics_1000010549.png`

本文はスライド47 (`descriptive-statistics-1000010546.md`) と同一で、図の注目のさせ方だけが異なる。

### 多変数 質的データの視覚化 モザイクプロット行列

- 多数の質的変数の組み合わせで、割合を面積で表したモザイクプロットを作成し、行列の形で並べたグラフ
  - メリット
    - 層別する構成と、層別した上での構成の組み合わせで割合を比較できる
  - デメリット・注意
    - 具体的な集計値は読み取れない
- 「複数の層別の組み合わせで構成比をみたい」ときはモザイクプロット行列

| Age | | | Survived: Yes | Survived: No |
| --- | --- | --- | --- | --- |
| | Adult | Male | 338 | 1,329 |
| | Adult | Female | 316 | 109 |
| | Child | Male | 29 | 35 |
| | Child | Female | 28 | 17 |

> 図: 右上のプロットに Survived (No / Yes) の目盛りが加わり、年齢の比のプロットには 109 と 2,092 の数値が書き込まれている。
>
> DDASH-L


---

### 積み上げ棒グラフと100%積み上げ棒グラフ (表計算のスクリーンショット)

> Source: `notes/images/Descriptive statistics_Screenshot_2024-06-23_at_0.30.43.png`

2つのグラフが並ぶ。いずれも系列は フロア(青) と キッチン(橙)、横軸は1から10のカテゴリ、表題はどちらも既定の Chart Title。

- 左: 実数の積み上げ棒グラフ。縦軸0-20,000で、合計は12,000程度から18,000程度へ増加する。
- 右: 100%積み上げ棒グラフ。縦軸0%-100%で、フロアの比率は50%台前半からわずかに低下する。


---

### 検定手法の選択フロー

> Source: `notes/images/Descriptive statistics_1000006035.png`

軸は データの種類 / 対応 / 正規性 / 標本数 / 代表的な手法。

| データの種類 | 対応 | 正規性 | 標本数 | 代表的な手法 |
| --- | --- | --- | --- | --- |
| カテゴリー | なし | - | 2群以上 | カイ二乗検定 |
| カテゴリー | あり | - | 2群 | マクネマー検定 |
| カテゴリー | あり | - | 3群以上 | コクランのQ検定 |
| その他 | なし | あり | 2群 | ウェルチのt検定 |
| その他 | なし | あり | 3群以上 | 分散分析 |
| その他 | なし | なし | 2群 | マンホイットニーのU検定 |
| その他 | あり | あり | 2群 | 対応のあるt検定 |
| その他 | あり | あり | 3群以上 | 反復測定分散分析 |
| その他 | あり | なし | 2群 | ウィルコクソンの符号順位検定 |
| その他 | あり | なし | 3群以上 | フリードマン検定 |

## 3種の平均の大小関係 (`1dataset-captura-de-pantalla-2024-05-26-a-la-s-22-28-48.md`)

> Source: `notes/images/1dataset_Captura_de_pantalla_2024-05-26_a_la(s)_22.28.48.png`

算術平均 >= 幾何平均 >= 調和平均

## 尺度がもつ情報量のイメージ (`exp-statistics-and-math-screenshot-2024-07-28-at-14-55-22.md`)

> Source: `notes/images/[EXP]Statistics and Math_Screenshot_2024-07-28_at_14.55.22.png`

尺度がもつ情報量のイメージ

入れ子の枠で、外側から内側へ尺度と情報量を対応させた図。

| 尺度 | もつ情報 |
| --- | --- |
| 名義尺度 | 区別 |
| 順序尺度 | 区別 + 順序 |
| 間隔尺度 | 区別 + 順序 + 加減法 |
| 比例尺度 | 区別 + 順序 + 加減法 + 四則演算 |

## `statistical-relation-between-multiple-variables-1000010604.md`

### 因果関係と相関関係 (講義スライド)

> Source: `notes/images/Statistical relation between multiple variables_1000010604.png`
>
> 動画の再生画面。中央に一時停止アイコンが重なる。

### 因果関係と相関関係

- 因果関係と相関関係とは(大辞林第三版)
  - 相関関係
    - 一方が変われば他方も変わるというような関係。
  - 因果関係
    - いくつかの事柄の関係において、一方が原因で他方が結果であるというつながりのあること。
- どちらも物事の関係を指す言葉
- 相関関係にあるが、因果関係はないいくつかの事例を紹介する

> 図: 「原因」と「結果」の2つの円。実線の片矢印が因果関係、破線の双方向矢印が相関関係を示す。

## `exp-statistics-and-math-screenshot-2024-07-02-at-1-39-37.md`

### 前向き研究と後ろ向き研究(復習) (講義スライド 22)

> Source: `notes/images/[EXP]Statistics and Math_Screenshot_2024-07-02_at_1.39.37.png`

### 前向き研究と後ろ向き研究(復習)

- 後ろ向き研究: 現在から過去に向かってデータの観察を遡る、結果から原因を探る
  - 後ろ向きケースコントロール研究などがある

今回の例は後ろ向き研究

> ※ケースコントロール研究: コホート研究とは逆に、はじめに結果であるイベント発生の有無に着目し、イベントを発生したケースと発生していないコントロールを同定し、過去に遡って原因と想定している曝露状況を調査するデザイン

図: 左に「奇形」(橙の人型5)と「非奇形」(青の人型5)の2群を置き、それぞれ右へ矢印を引いて「服用群」と「非服用群」に振り分ける。奇形群は服用群3・非服用群2、非奇形群は服用群4・非服用群1。

> 出典: 丹後, 松井(1995), 医学統計学ハンドブック, 朝倉書店.
>
> DDASH-L

## `inferential-statistics.md`

### 統計の教科書の目次 (第7章 確率分布)

> Source: `notes/images/Inferential statistics_image.jpg`

> xiv

| 節 | 表題 | 頁 |
| --- | --- | --- |
| 第7章 | 確率分布 | 195 |
| 7.1 | 標本抽出 | 196 |
| 7.1.1 | 全数調査 | 196 |
| 7.1.2 | 標本調査 | 197 |
| 7.1.3 | 単純無作為抽出法と系統抽出法 | 197 |
| 7.1.4 | 層化抽出法 | 197 |
| 7.1.5 | クラスター抽出法と多段抽出法 | 198 |
| 7.2 | 確率分布のまとめ | 198 |
| 7.3 | ベルヌーイ試行 | 200 |
| 7.4 | 幾何分布 | 201 |
| 7.5 | 二項分布 | 203 |
| 7.6 | ポアソン分布 | 205 |
| 7.7 | 一様分布 | 206 |
| 7.8 | 確率密度関数 | 207 |
| 7.9 | 正規分布 | 208 |
| 7.10 | 指数分布 | 209 |
| 7.11 | χ^2 分布 | 210 |
| 7.12 | t 分布 | 212 |
| 7.13 | F 分布 | 213 |
| | チェックシート | 215 |
| | 索引 | 217 |

> 7.1.3 と 7.1.4 の頁は原表では 197 が重なって印字されている。


---

### 両側検定の採択域と棄却域

> Source: `notes/images/Inferential statistics_3be2388e-1bc6-4fa6-97cb-75ad654f41ba.png`

数直線を2つの境界点で三分した図を上下2本並べ、間に or と記す。両端が棄却域(赤の実線)、中央が採択域(破線)。上の図は左の棄却域に、下の図は右の棄却域に統計量 t のピンが立つ。

- 棄却域
- 採択域
- 棄却域


---

### 両側検定で採択される場合

> Source: `notes/images/Inferential statistics_8e9def95-a4cc-4ce7-90fb-737c60bc2f45.png`

数直線を2つの境界点で三分した図。両端が棄却域(赤の実線)、中央が採択域(破線)。統計量 t のピンは採択域に立つ。

- 棄却域
- 採択域
- 棄却域


---

### 片側検定の採択域と棄却域

> Source: `notes/images/Inferential statistics_286df7c6-d0cd-4b4d-959a-5a16302feedb.png`

数直線を境界点で二分した図。左側が採択域(破線)、右側が棄却域(赤の実線と矢印)。採択域の側に統計量 t のピンが立つ。

- 採択域
- 棄却域


---

### 左側検定で採択される場合

> Source: `notes/images/Inferential statistics_936a410e-d73a-4dc0-a8d1-5cbb2d2c2ec8.png`

数直線を境界点で二分した図。左側が棄却域(赤の実線)、右側が採択域(破線)。統計量 t のピンは採択域に立つ。

- 棄却域
- 採択域


---

### 左側検定で棄却される場合

> Source: `notes/images/Inferential statistics_48504573-a60a-4316-9994-434de0917f73.png`

数直線を境界点で二分した図。左側が棄却域(赤の実線)、右側が採択域(破線)。統計量 t のピンは棄却域に立つ。

- 棄却域
- 採択域


---

### 右側検定で棄却される場合

> Source: `notes/images/Inferential statistics_ded26b14-963c-459a-9fe6-89535ff1f2f1.png`

数直線を境界点で二分した図。左側が採択域(破線)、右側が棄却域(赤の実線)。統計量 t のピンは棄却域に立つ。

- 採択域
- 棄却域


---

### 両側検定の採択域と棄却域 (統計の参考書)

> Source: `notes/images/Inferential statistics_image-1722173125511.jpg3253473728257746506.jpg`

(3) 対立仮説 H1 の選び方によって、次の3通りに分かれる。

(i) θ != θ0 のとき: すなわち、両側検定を行うとき:

- 確率変数 T の従う確率分布

> 図: 釣鐘形の確率密度。中央が採択域((確率) = 0.95 となる領域)、両裾が棄却域(それぞれ(確率) = 0.025 となる領域)。注記「合わせて(確率) = 0.05 となっています。」「グラフの両側に棄却域があります。」

上のグラフのように、採択域((確率) = 0.95)と棄却域((確率) = 0.05)とを分けて、実現値 t がどちらの領域に含まれるかをチェックします。

> 上端に手書きで「(i)(ii)(iii)」の書き込み。


---

### 右側検定の採択域と棄却域 (統計の参考書)

> Source: `notes/images/Inferential statistics_image-1722173153823.jpg8637805806235736784.jpg`

帰無仮説 H0 は棄却される

ことになります。そして、対立仮説 H1 が採択されます。

(ii) θ0 < θ のとき: すなわち、右側検定を行うとき:

- 確率変数 T の従う確率分布

> 図: 釣鐘形の確率密度。左側が採択域((確率) = 0.95 となる領域)、右裾が棄却域((確率) = 0.05 となる領域)。注記「グラフの右側に棄却域があります。」

上のグラフのように採択域と棄却域を設定します。

(a) 実現値 t が採択域に含まれる... [図: 採択域に t のピンが立つ数直線]


---

### 左側検定の採択域と棄却域 (統計の参考書)

> Source: `notes/images/Inferential statistics_image-1722173171354.jpg4612772565458577062.jpg`

(iii) θ < θ0 のとき: すなわち、左側検定を行うとき:

- 確率変数 T の従う確率分布

> 図: 釣鐘形の確率密度。右側が採択域((確率) = 0.95 となる領域)、左裾が棄却域((確率) = 0.05 となる領域)。注記「グラフの左側に棄却域があります。」

上のグラフのように採択域と棄却域を設定します。

(a) 実現値 t が採択域に含まれる... [図: 採択域に t のピンが立つ数直線]

帰無仮説 H0 は採択される


---

### 手順1: 仮説を立てる (カイ二乗検定の例)

> Source: `notes/images/Inferential statistics_Screenshot_2024-07-28_at_21.39.52.png`

#### 手順1: 仮説を立てる

仮に

「期待度数(理論値をもとに得られる度数)を計算するための理論が正しい」

と考えてみる。これが帰無仮説になる。このとき、対立仮説は「いずれかの期待度数を計算するための理論は正しくない」となる。

- H0: カレーの好きな割合は 0.8 である。
- H1: カレーの好きな割合が 0.8 でない。


---

### 手順2: 有意水準の設定

> Source: `notes/images/Inferential statistics_Screenshot_2024-07-28_at_21.40.03.png`

#### 手順2: 有意水準の設定

有意水準は、ここでも

α = 0.05

と設定しよう。


---

### 手順3: 検定統計量の決定 (適合度検定)

> Source: `notes/images/Inferential statistics_Screenshot_2024-07-28_at_21.40.13.png`

#### 手順3: 検定統計量の決定

ここでは、観測度数と期待度数のばらつきが許容範囲かどうかの判定基準となる検定統計量を考える。

> 図14.2 適合度検定の検定統計量
>
> 適合度検定 検定統計量が従う分布
>
> χ^2 = (f1 - e1)^2 / e1 + (f2 - e2)^2 / e2 ≈ χ^2_(k-1)
>
> f_i: 観測度数 / e_i: 期待度数
>
> 注記: 自由度 k-1(k はカテゴリの数)の χ^2 分布に近似的に従う


---

### 手順4: 棄却域の設定

> Source: `notes/images/Inferential statistics_Screenshot_2024-07-28_at_21.40.41.png`

#### 手順4: 棄却域の設定

ここでの棄却域は、有意水準、検定統計量が従う分布と自由度から決めることができる。ここでは、検定統計量 χ^2 は

自由度1 (= 2 - 1)の χ^2 分布に近似的に従う

ので、棄却域(上側5%)は χ1^2(0.05) = 3.84 より

[3.84, ∞)

である。

また、判定の基準になる

カットオフ値は 3.84

である。

> 図: 自由度1の χ^2 分布。0 から単調減少する曲線で、3.84 より右側に斜線の網かけ。


---

### 手順5: 判定 (実データによる適合度検定)

> Source: `notes/images/Inferential statistics_Screenshot_2024-07-28_at_21.40.55.png`

#### 手順5: 判定

いよいよ、アンケートから得られた

観測データを検定統計量 χ^2 に代入して検定統計量の実現値 χ0^2

を求める。

> 図14.3 実データによる判定
>
> 適合度検定 値を代入して判定

観測度数

| 好き | 嫌い | 合計 |
| --- | --- | --- |
| 250 | 50 | 300 |

期待度数

| 好き | 嫌い | 合計 |
| --- | --- | --- |
| 240 | 60 | 300 |

> ばらつきを調べるには... (観測度数 - 期待度数)^2 / 期待度数


---

### 適合度検定の計算と判定結果

> Source: `notes/images/Inferential statistics_Screenshot_2024-07-28_at_21.41.17.png`

このとき、観測度数 f1, f2 及び期待度数 e1, e2 は

f1 = 250, f2 = 50, e1 = 240, e2 = 60

となる。ただし、期待度数は次のように計算される。

#### 期待度数の計算方法

表14.1より、全国のカレーの嗜好率は 0.8 であるので、この割合をもとに期待度数を計算すると

- 好き: 300 x 0.8 = 240
- 嫌い: 300 x 0.2 = 60

となる。

したがって、χ0^2 の値は

χ0^2 = (f1 - e1)^2 / e1 + (f2 - e2)^2 / e2 = (250 - 240)^2 / 240 + (50 - 60)^2 / 60 = 2.08

であるので、この値はカットオフ値である 3.84 を超えない。したがって、この場合は

帰無仮説は棄却されない

ことになる。

判定結果: 帰無仮説は棄却されない。

「χ0^2 の値は、棄却域に含まれないので、帰無仮説は棄却されない。したがって、全国カレー嗜好率調査の結果を疑う余地はこのデータからはない。」

## 確率分布の分類 (`probability-screenshot-2024-08-06-at-7-50-19.md`)

> Source: `notes/images/probability-screenshot-2024-08-06-at-7-50-19.png`

| 分類 | 分布 |
| --- | --- |
| 離散型確率分布(1変数) | ベルヌーイ分布 / 二項分布 / ポアソン分布 / 幾何分布 / 負の二項分布 |
| 連続型確率分布(1変数) | 正規分布 / 指数分布 / ガンマ分布 / χ^2 分布 / t 分布 / F 分布 / コーシー分布 |
| 離散型確率分布(2変数) | 多項分布 |
| 連続型確率分布(2変数) | 2次元正規分布 |

## 二項分布の確率関数 (`binomial-distribution-1000004793.md`)

> Source: `notes/images/binomial-distribution-1000004793.png`

P(X = k) = nCk p^k (1 - p)^(n-k)　(k = 0, 1, 2, ..., n)

## 確率の木の断片 (解説図) (`math-screenshot-2024-08-20-at-17-46-30.md`)

> Source: `notes/images/math-screenshot-2024-08-20-at-17-46-30.png`

画像の左右が切れた木構造の図。根が 100%、そこから A (50%) と 50% の節に分かれ、50% はさらに B (30%) と 20% に、20% は C (10%) と D (10%) に分かれる。

読める吹き出しの断片: 「...り返して...に...す」「次...」

## Descriptive statistics

- 統計検定2級
    - 推測のためのデータ収集法（観察研究と実験研究、各種の標本調査法、フィッシャーの3原則）
    - 確率（統計的推測の基礎となる確率、ベイズの定理）
    - 確率分布（各種の確率分布とその平均・分散）
    - 標本分布（標本平均・標本比率の分布、二項分布の正
    規近似、七分布・カイニ乗分布、F分布）
    - 推定（推定量の一致性・不偏性、区間推定、母平均・
    母比率・母分散の区間推定）
    - 仮説検定（p値、2種類の過誤、母平均・母比率・母
    分散の検定［1標本、2標本］）
    - カイニ乗検定（適合度検定、独立性の検定）
    - 線形モデル（回帰分析、実験計画）

## 記述統計学の営為

## Representative value

## Visualization(4 x60K speed)

## Single dataset

- 1変数データ（中心傾向の指標、散らばりの指標、中心と散らばりの活用、時系列データの処理）

**`QL`**


**`QN`**

**`QL`**


**`QN`**


## Multiple dataset

- 2変数以上のデータ（散布図と相関、カテゴリカルデータの解析、単回帰と予測）

**`QL`**


**`QN`**


**`QL`**


**`QN`**


代表値、分散と標準偏差、相関と相関係数、最小二乗法と回帰直線

回帰分析

`[��A����(1)](http://www.aoni.waseda.jp/abek/document/regression-1.html)`

統計には色々な道具があるが、メリットとデメリットを理解してどう使い分けるかが重要。

Simpson’s paradox

### 指数

<aside>
 ある値を基準にして、他の値を基準値に対する**比**で表したもの

異なる時点・地点での数量の比較を

数字は人間が生み出したが、客観的で共通認識を作れて良い

</aside>

https://ai-trend.jp/basic-study/basic/distribution/

積率母関数

[積率母関数とは？モーメントの求め方も解説 | AVILEN AI Trend](https://ai-trend.jp/basic-study/basic/moment-generating-function/)

(以上)二級の本の目次

[３分でわかる！「自由度」の意味（なぜ n-1 なのか）](https://blog.apar.jp/data-analysis/5952/)

- **reproductive_property**
    
    試行回数を無限に増やせば正規分布に近くなるという性質。
    

<aside>
 飛ばしてるけど必ずやりたいこと:確率密度関数の導出

</aside>

degree_of_freedom: 自由に値を取れるデータの数のこと。サンプルサイズnの標本の自由度はnであり、基本的にはサンプルサイズがそのまま自由度となります。


- Arbitrary visualisation
    
    `![1000010601.png](../images/descriptive-statistics-1000010601.png)`
    
    - 不適切な印象操作
        
        `![1000010592.png](../images/descriptive-statistics-1000010592.png)`
        
        `![1000010594.png](../images/descriptive-statistics-1000010594.png)`
        
        `![1000010595.png](../images/descriptive-statistics-1000010595.png)`
        
        `![1000010596.png](../images/descriptive-statistics-1000010596.png)`
        
        `![1000010597.png](../images/descriptive-statistics-1000010597.png)`
        
        `![1000010598.png](../images/descriptive-statistics-1000010598.png)`
        
        `![1000010599.png](../images/descriptive-statistics-1000010599.png)`
        
        `![1000010600.png](../images/descriptive-statistics-1000010600.png)`
        
        `![1000010602.png](../images/descriptive-statistics-1000010602.png)`
        
    - データの改ざん
    
    `![1000010593.png](../images/descriptive-statistics-1000010593.png)`
    

`![1000010552.png](../images/descriptive-statistics-1000010552.png)`

`![1000010545.png](../images/descriptive-statistics-1000010545.png)`

ヒストグラムは量的データを区切っており、質的データと扱いが似ている。

|  | 1var | 2var | 3var |
| --- | --- | --- | --- |
| Qualitative |  | ~~積み上げ棒グラフ~~
~~層別帯グラフ~~
モザイクプロット | モザイクプロット行列？ |
| Quantitative |  | 散布図
条件付散布図は**質量量**とも言える | 散布図行列？ |
| Mixture |  | 質量量: 層別ヒストグラム
~~層別箱ひげ図~~ | 質質量: Heat map |

`![Screenshot 2024-06-23 at 0.30.43.png](../images/descriptive-statistics-screenshot-2024-06-23-at-0-30-43.png)`

Stacked Bar chart, 集合棒グラフ

層別Strip chart

# Box-and-whisker plot, 層別Box-and-whisker plot

# Line-graph

- Mosaic plot
    
    `![1000010549.png](../images/descriptive-statistics-1000010549.png)`
    
    `![1000010548.png](../images/descriptive-statistics-1000010548.png)`
    
    `![1000010547.png](../images/descriptive-statistics-1000010547.png)`
    
    `![1000010546.png](../images/descriptive-statistics-1000010546.png)`
    

# 1-variable

# Multiple-variables

バイオリンプロット

折れ線グラフ

### 量質混在

層別箱ひげ図

層別ヒストグラム

ヒートマップ

# 予測

データセットを要約する（分布と広がりに関するインサイトを与える）。

$\text{Average}$: どこら辺に一番データが集まっているか

$\text{Variance}$: どんくらい中心から離れているか

- classification of research
    - experimental research
    - observational research
- 母集団に関して主張したい仮説とは逆の仮説 (帰無仮説) を立てる
- その仮説が正しいとしたとき、標本調査の平均や割合より算出される検定統計量の分布を考える
    
    
    
    
    ```text
    データの種類 / 対応 / 正規性 / 標本数 / 代表的な手法
    カテゴリー
    ├── 対応なし ─────────── 2群以上 ── カイ二乗検定
    └── 対応あり
        ├────────────────── 2群 ────── マクネマー検定
        └────────────────── 3群以上 ── コクランのQ検定
    その他
    ├── 対応なし
    │   ├── 正規性あり
    │   │   ├── 2群 ────── ウェルチのt検定
    │   │   └── 3群以上 ── 分散分析
    │   └── 正規性なし
    │       └── 2群 ────── マンホイットニーのU検定
    └── 対応あり
        ├── 正規性あり
        │   ├── 2群 ────── 対応のあるt検定
        │   └── 3群以上 ── 反復測定分散分析
        └── 正規性なし
            ├── 2群 ────── ウィルコクソンの符号順位検定
            └── 3群以上 ── フリードマン検定
    ```
    
- 調査結果からその検定統計量の値を計算する
- 検定統計量の出現する確率p値を算出する
- p値があらかじめ定めておいた有意水準 (通常5％) より小さければ、帰無仮説を棄却、大きければ帰無仮説の判定を保留する。

[【完全版】検定方法の選び方｜Staat](https://corvus-window.com/select_hypothesis_testing_by_sanplenum/)

## 統計学は、精緻で美しい道具だ

なぜ「精緻な」をつけたかというと、　「統計学は、単なる道具だ」というと、統計学の基盤をなす数学に対する敬意が欠けると思うからだ。

統計学は「美しい」、しかしこれは陥りがちな罠である。それ自体の体系に目を奪われ、実践する力がなくなってしまうのは好ましくない。

精緻で美しいが、統計学はあくまで道具である。これを忘れないでいよう。

「道具であることを忘れない」ためには、「目的を考え抜く」ことが重要だ。なぜデータを記述するのか？なぜ仮設検定をするのか？そもそもなぜこの調査をやっているのか？常に目的を考えよう。

### テーマの設定

- PPDAC
    
    ### STEP 1 Problem 問題
    
    テーマを設定し、そこでの課題を考え、具体的に問題をとらえる。
    
    ### STEP 2 Plan 計画
    
    1. 問題の重要度を測る指標、その変動に影響を与える要
    因系の指標を決定する。
    2. 明らかにしたい仮説を設定する。
    3. 必要なデータや統計資料は何かを考え、その収集計画を立てる。
    4. 分析の見通しを立てる。
    
    ### STEP 3 Data 収集
    
    1. データや統計資料を集める。
    2. データテーブルに整理する。
    
    ### STEP 4 Analysis 分析
    
    表やグラフを作成したり、代表値を計算したりして、デー
    タや統計資料をまとめる。
    分析では、
    ・全体の傾向をみる
    ・条件の違いやグループに分けて、比較する
    ・２つの変数の関連性をみる
    ・２つの変数の因果関係をみる
    ・時間経過による変化をみる
    ・対象を分類する
    などを行う。
    
    ### STEP 5 Conclusion 結論
    
    1. 分析の結果を読み取る。
    2. 最初の仮説に対して判断する。
    3. 問題の解決策を提案する。
    
1. 仮仮説を設定しつつデータの探索
2. 仮説の設定
3. 必要な情報の収集・記述
4. 仮説検定

# Correspondence, Mapping(Function), Relation

---

# 1dataset

# 1 Size of data

沢山のデータがあると一目では何も考察を得ることができません。

そのため、データを一つの数字で表すことを試みます。

## Average

|  | Excel | Python | Definition | Pros | Cons | Examples |
| --- | --- | --- | --- | --- | --- | --- |
| Arithmatic Mean | `AVERAGE()`
`AVERAGEA()`
`AVERAGEIF()`
`AVERAGEIFS()` | `st.mean()`
 |  |  |  |  |
| Trim Mean | `TRIMMEAN()` |  |  |  |  |  |
| Geometric Mean | `GEOMEAN()` | `st.geometric_mean()` |  |  |  |  |
| Harmonic Mean | `HARMEAN()` | `st.harmonic_mean()` |  |  |  |  |
- Excelに関する補足
    
    `AVERAGEA()`
    
    数字以外のものを0とみなす。
    
    論理値は `TRUE` を1と、 `FALSE` を0とみなす。
    
    `AVERAGEIF()` 
    
    AUG1: Range, AUG2: Condition, AUG3: Value Range
    
    `AVERAGEIFS()`
    
    AUG1: Range, AUG2: Condition, AUG3: Value Range, …
    
- Pythonに関する補足
    
    

### 算術平均（相加平均）

$$
A=\frac{1}{n}\sum_{i=1}^{n}k_{i}
$$

### 三点平均

$$
A=\frac{Q_{1}+2Q_{2}+Q_{3}}{4}
$$

### 加重平均

$$
A=\sum_{i=1}^{n}w_{i}x_{i}\quad(\sum_{i=1}^{n}w_{i}=1)
$$

### 幾何平均

$$
A=\sqrt[n]{x_{1}\times x_{2}\times x_{3}\times ... \times ...x_{n}}
$$

### 調和平均

$$
A=\frac{1}{\frac{1}{n}\sum_{i=1}^{n}\frac{1}{x_{i}}}
$$


## Median

データを小さい順・大きい順に並べた時の、中心の値。もし中心の値が2個ある場合はその平均値。

|  | Excel | Python | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- | --- |
| 中央値 | `MEDIAN()` | `st.median()`
`st.median_low()`
`st.median_high()` |  | 平均値に比べ、外れ値に影響を受けづらい。 |  |  |
- Python
    
    `st.median_low()`は、中央値が二つの数字にまたがる際、二数の平均ではなく小さい方の数字を中央値として返すコマンド。
    
    `st.median_high()`は、中央値が二つの数字にまたがる際、二数の平均ではなく大きい方の数字を中央値として返すコマンド。
    

## Mode

最も頻繁に現れる値。

|  | Excel |  | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- | --- |
| 最頻値 | `MODE.SNGL()`
`MODE.MULT()` |  |  |  |  |  |

## Max & Min

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 最小値 | `MIN()`
`MINA()`
`MINIFS()` | データの中で最も小さい値 |  | 外れ値に影響を受けやすいこと。 |  |
| 最大値 | `MAX()`
`MAXA()`
`MAXIFS()` | データの中で最も大きい値。 |  |  |  |

## Order

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 最大値からカウントしてn番目の値を返す | `LARGE()` | 全てのデータの合計を、データの個数で割る。 |  | 外れ値に影響を受けやすいこと。 |  |
| 最小値からカウントしてn番目の値を返す | `SMALL()` | 最小値と最大値とその周辺の観測値を除いて算術平均をとる。あらかじめ「外れ値」は定義しておく。 |  |  |  |
| 順位を返す | `RANK.EQ()`
※1
`RANK.AVG()`
※2 |  |  |  |  |

# 2 Deviance

## 2.1 変動

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 変動 | `DEVSQ()` | 各データの偏差の2乗、の合計。 |  |  |  |

## 2.2 分散

`赤字の関数`では

- 空のセル
- 文字列
- 論理値

のセルは無視される。

`青字の関数`では

- 空のセルは無視される。
- 文字列は0と見做される。
    
    <aside>
    
    
    この機能のために正しい結果を得られなくなる可能性がある。
    
    </aside>
    
- 論理値は以下のように見做される。
    - `TRUE` が1
    - `FALSE` が0

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 分散（標本分散？） | `VAR.P()`
`VARP()`
`VARPA()` | 変動をデータの数で割ったもの。
各データの偏差の2乗、の平均。 |  |  |  |
| 不偏分散（標本分散？） | `VAR.S()`
`VAR()`
`VARA()` | 引数の数値を正規母集団と見做して**不偏分散**（母集団の分散の推定値）を求める。 |  |  |  |

<aside>
 The `.P` in `VAR.P()` stands for "Population", which means the function calculates the variance for the entire population.

The `.S` in `VAR.S()` stands for "Sample", which means the function calculates the variance for a sample of the population.

</aside>

## 2.3 標準偏差

`赤字の関数`では

- 空のセル
- 文字列
- 論理値

のセルは無視される。

`青字の関数`では

- 空のセルは無視される。
- 文字列は0と見做される。
    
    <aside>
    この機能のために正しい結果を得られなくなる可能性がある。
    
    </aside>
    
- 論理値は以下のように見做される。
    - `TRUE` が1
    - `FALSE` が0

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 標準偏差（標本標準偏差？） | `STDEV.P()`
`STDEVP()`
`STDEVPA()` | 分散の平方根。標本の標準偏差を求める。 |  |  |  |
| 不偏標準偏差（標本標準偏差？） | `STDEV.S()`
`STDEV()`
`STDEVA()` | 引数の数値を正規母集団の標本とみなして、**不偏標準偏差**（母集団の標準偏差の推定値）を求める。 |  |  |  |

## 2.4平均偏差

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 標準偏差 | `AVEDEV()` | データの散らばり具合を表す値。平均偏差が大きいほど散らばり具合が大きい。 |  |  |  |

## 2.5 四分位数

中央値と同様に、ちょうど良い値がない場合は補間（境界にある2つの値の平均をとること）が行われる。

**Excel**

- 文字列
- 論理値
- 空のセル

は無視される。

`QUARTILE()`と `QUARTILE.INC()`は互換可能。

`.INC`は “Include”の略で、0と100を含むことを表す。

`.EXC`は “Exclude”の略で、0と100を含まないことを表す。第二引数で0や4を指定すると `[#NUM!]`を返す。

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 第0四分位数=最小値 | `QUARTILE(_, 0)`
`QUARTILE.INC(_, 0)` |  |  |  |  |
| 第1四分位数 | `QUARTILE(_, 1)`
`QUARTILE.INC(_, 1)`

`QUARTILE.EXC(_, 1)` |  |  |  |  |
| 第2四分位数=中央値 | `QUARTILE(_, 2)`
`QUARTILE.INC(_, 2)`

`QUARTILE.EXC(_, 2)` |  |  |  |  |
| 第3四分位数 | `QUARTILE(_, 3)`
`QUARTILE.INC(_, 3)`

`QUARTILE.EXC(_, 3)` |  |  |  |  |
| 第4四分位数=最大値 | `QUARTILE(_, 4)`
`QUARTILE.INC(_, 4)` |  |  |  |  |

Both average deviation (or mean absolute deviation) and standard deviation are zzmeasures of dispersion in a dataset, meaning they describe the spread of the data points.

The average deviation is calculated by taking the average of absolute differences between each data point and the mean of the dataset.

The 'absolute difference' is the absolute value of the difference between two numbers. It is the positive value of the subtraction of two values, regardless of which number is larger. It's a measure of the distance between these two values on the number line.

On the other hand, the standard deviation is calculated by taking the square root of the average of the squared differences from the mean.

The primary difference between the two lies in how they handle outliers. The standard deviation is more sensitive to outliers because it squares the differences. This means that a large outlier could significantly affect the standard deviation. The average deviation, by using absolute differences instead of squares, is less influenced by outliers.

# 3 Misc

## 歪度・尖度

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 歪度 | `SKEW()`
`SKEW.P()` |  |  |  |  |
| 尖度 | `KURT()`
 |  |  |  |  |

$$
\frac{n(n+1)}{(n-1)(n-2)(n-3)}\sum(\frac{x_{i}-\bar{x}}{s})^{4}-\frac{3(n-1)^{2}}{(n-2)(n-3)}\\{}\\n:標本の数\\x_{i}:各データの値\\\bar{x}:算術平均\\s: 標準偏差
$$

---

# Statistical correspondence

### not statistically correspondent

主体に注目！

異なる個体に対してそれぞれの条件で測定したという意味になります．

個体の属性（年齢や性別など）による差を比較する際に用いるデータ。

- ex
    
    社会人の男性・女性ごとにアンケートして得られたデータ
    
- ex
    
    年代ごとのワインに対する味覚調査で得られたデータ
    
    年代ごとのワインに対する味覚調査
    

### statistically correspondent

条件に注目！

同一の個体に対してそれぞれの条件で測定したという意味になります。方法論・条件の要因を調べることができる。

時間経過やイベントの発生前後での差を比較する際に用いるデータ。

- ex
    
    社会人に5年前の年収と現在の年収を調査した結果，得られたデータは対応のあるデータとなります．
    
- ex

---

# Statistical relation between multiple variables

`![1000010604.png](../images/statistical-relation-between-multiple-variables-1000010604.png)`

# Quantitative - Quantitative

## Visualization

## 相関係数

## 共分散

# Quantitative - Qualitative

相関比

# Qualitative - Qualitative

クラメールの連関係数

---

# SV QL

# Bar chart,

カテゴリの度数。

見やすい順に並べ替えられる。

「全体の中で占める割合」はわからない。

# Pareto chart

->Relative frequency知りたかったら、Pareto chart使う！

カテゴリを度数が大きい順に並べ、その割合を折れ線グラフで描く。

Pros: どの項目がどれくらい影響したか分かる。ボトルネックがわかる。

Cons: 縦軸が左右で分かれるため見づらい。

# Pie chart=面積が大事

割合を知りたい時

Cons: Pie chart 同士を比較することは困難

# Strip chart

# SV QN

ヒストグラム

箱ひげ図

折れ線グラフ

バイオリンプロット


# MV QL
# MV QN

## Inferential statistics

**`推定`**：標本（を確率変数として統計量の従う確率分布を用いて）から母数 $\theta$ を求めようとする

**`検定`**：母数 $\theta$ の仮説はあるが、その真偽を判断する

# Sample survey

全ての対象を調査するのが非現実的な時は、いくつかの標本sampleをとってそれらで統計値を出す。

- 具体例
    - テレビの視聴率
    - 投票調査
    - 世論調査
    - パソコン普及率
    - 人口統計
    - 市場調査
    - 顧客満足度調査
    - 薬品検査

## 手順

1. 抽出
2. サンプルの特徴・特性を見つける
3. 母集団の特徴・特性を推定
4. 推定の真偽を検定

## 1 抽出

- 抽出の方法
    1. 復元抽出
    2. 非復元抽出

母集団の要素の個数が

1. 無限
    1. 復元抽出と非復元抽出でも結果は同じ
2. 有限
    1. ある程度以上
        1. 近似的に復元・非復元抽出の結果は等しいとみなせる。
        2. 抽出法の違いによる影響を考慮しないで済む。
        3. 確率・統計の方法を用いることができる。
            1. 各要素に確率を付随させる
            2. 母集団の確率分布・要素と確率変数
    2. ある程度以下
        1. 復元抽出と非復元抽出では結果は異なりうる
            1. 母集団の要素の個数が少ないほど取り出された要素1個の存在価値が大きくなる（情報量が大きくなる）

## 2 サンプルの統計量から母集団の統計量を推定する

標本の代表値から、母集団の代表値を推測する。

## Estimation

<aside>
Population parameter $\theta$

- population mean $\mu$
- population variance $\sigma^{2}$
- population proportion $p$
</aside>

を求める方法は以下2通り。

| 推定方法 | イメージ |
| --- | --- |
| 点推定 | $\theta$ はズバリ **$\hat{\theta}$** である |
| 線推定 | $\theta$ は(95%か99%の確率で) $a$ と $b$ の間である |

## Point estimation

$$
\hat{\theta}=T(x_{1},x_{2},x_{3},...,x_{n})
$$

以上の計算をし、 $\hat{\theta}$ を $\theta$ とみなす。

| **Key** | **Value** |
| --- | --- |
| Input | $x_{1},x_{2},x_{3},...,x_{n}$ |
| Function | $T$ |
| Output | $\hat{\theta}$ |

$$
\theta = E[T(X_{1},X_{2},X_{3},...,X_{n})]
$$

が成り立つなら、この $T(X_{1},X_{2},X_{3},...,X_{n})$を$\theta$を普遍推定量という

### 不偏推定量

実際の標本の大きさは無限に大きいものではない（=中心極限定理が適用できない）ため、母平均の推定値は、実際の値と完全には一致しない。

Standard error 

推定量がどのくらい正しいものかを表す。standard deviation of sample data

## Interval estimation

$$
P(a\le\theta\le b)=1-\alpha
$$

| **Key** | **Value** |
| --- | --- |
| Input | $x_{1},x_{2},x_{3},...,x_{n}$ |
| Function | $T$ |
| Output | $a, b$ |

- Inferential
    
    
    ### 全てを対象でデータを集めるのは非現実的である
    そのため、
    母集団から標本を取り出す
    標本調査をして、その特性となる値を全体(母集団)を特徴付ける値(母数)と考える。
    
    
    - 母集団universe/population
        - 有限個の要素からなる
        - 無限個の要素からなる
    - 要素を取り出す
        - 復元抽出sampling with replacing
            
            一度取り出した要素を再び母集団に戻してまた抽出する
            
        - 非復元抽出sampling without replacing
            
            一度取り出した要素を二度と母集団に戻さないで抽出していく
            
    - 母集団は、多いほど良い。、
        
        確率pで起こる事象において、試行回数を増やすほど、その事象が実際に起こる確率はpに近づく
        
        大数の法則を元にすると、母集団から抽出された標本から母平均を推測する場合には、サンプルサイズが大きくなるほどより正確に母平均を推測できるということが分かります
        
    
    
    抽出方法の組成構造
    
    [[state of universe], [manner of sampling]]
    
    [[finite], [with replacing]]
    
    要は、取り出した集団の中でとったデータが母集団とあってるのか確かめるのがこの作業。
    
    確率変量
    (以下)
    
    
    (以下)
    
    
    (以下)
    
    
    母集団の特徴となる値母数θを
    母集団から取り出した標本=確率変数
    とみなして統計量の従う確率分布を用いて推測する
    初めから母数θ関する情報を与えられているが、その情報が果たして本当なのかを統計をした確率分布を用いて判断する作業を統計学で、
    
    最も重要な道具=確率分布（これ、今では納得できる）を使うという共通項。
    
    第7章 確率分布

    - 7.1 標本抽出
        - 7.1.1 全数調査
        - 7.1.2 標本調査
        - 7.1.3 単純無作為抽出法と系統抽出法
        - 7.1.4 層化抽出法
        - 7.1.5 クラスター抽出法と多段抽出法
    - 7.2 確率分布のまとめ
    - 7.3 ベルヌーイ試行
    - 7.4 幾何分布
    - 7.5 二項分布
    - 7.6 ポアソン分布
    - 7.7 一様分布
    - 7.8 確率密度関数
    - 7.9 正規分布
    - 7.10 指数分布
    - 7.11 $\chi^2$ 分布
    - 7.12 $t$ 分布
    - 7.13 $F$ 分布
    - チェックシート
    

# Hypothesis testing

## 1 仮説 $H_{0}$ と $H_{1}$を立てる

否定（棄却）したいが綺麗に計算できる仮説を帰無仮説 $H_{0}$ とする。

証明（採択）したいが綺麗に計算できない仮説を対立仮説 $H_{1}$ とする。

## 2 確率変数 $T$ の実現値 $t$ がthreshold(有意水準 $\alpha$ 或いは危険率 $\alpha$ )以上になるかどうか調べる

To elaborate on each type of test:

1. Right-tailed test (右側検定): This is a one-sided test where the alternative hypothesis states that the true value of the parameter is greater than what is specified in the null hypothesis. The critical region is in the right tail of the distribution[1].
2. Left-tailed test (左側検定): This is also a one-sided test, but the alternative hypothesis states that the true value of the parameter is less than what is claimed in the null hypothesis. The critical region is in the left tail of the distribution[1].
3. Two-tailed test (両側検定): In this case, the alternative hypothesis does not specify a direction. It simply states that the null hypothesis is incorrect. The critical regions are in both tails of the distribution[1][2].

The main difference between one-tailed (right or left) and two-tailed tests is that one-tailed tests have only one critical region, while two-tailed tests have two. This affects how we interpret the results and calculate p-values[1][4].

Citations:
[1] [https://www.ncl.ac.uk/webtemplate/ask-assets/external/maths-resources/statistics/hypothesis-testing/one-tailed-and-two-tailed-tests.html](https://www.ncl.ac.uk/webtemplate/ask-assets/external/maths-resources/statistics/hypothesis-testing/one-tailed-and-two-tailed-tests.html)
[2] [https://bookdown.org/content/50a3178d-5432-44a3-bb5c-1718ca3e1fe2/3-2-one-sided-vs-two-sided-tests.html](https://bookdown.org/content/50a3178d-5432-44a3-bb5c-1718ca3e1fe2/3-2-one-sided-vs-two-sided-tests.html)
[3] [https://stats.stackexchange.com/questions/601928/p-value-in-one-vs-two-sided-tests](https://stats.stackexchange.com/questions/601928/p-value-in-one-vs-two-sided-tests)
[4] [https://en.wikipedia.org/wiki/One-_and_two-tailed_tests](https://en.wikipedia.org/wiki/One-_and_two-tailed_tests)
[5] [https://stats-stackexchange-com.translate.goog/questions/452296/two-one-sided-hypothesis-tests-instead-of-a-two-sided-test?_x_tr_hl=es&_x_tr_pto=rq&_x_tr_sl=en&_x_tr_tl=es](https://stats-stackexchange-com.translate.goog/questions/452296/two-one-sided-hypothesis-tests-instead-of-a-two-sided-test?_x_tr_hl=es&_x_tr_pto=rq&_x_tr_sl=en&_x_tr_tl=es)

### Left-tailed test

```text
                    t
                    v
  ==========+--------------> T
    棄却域  |     採択域
```

```text
       t
       v
  ==========+--------------> T
    棄却域  |     採択域
```

`![image-1722173125511.jpg3253473728257746506.jpg](../images/inferential-statistics-image-1722173125511-jpg3253473728257746506.jpg)`

### Right-tailed test

```text
         t
         v
  --------------+==========> T
      採択域    |  棄却域
```

```text
                      t
                      v
  --------------+==========> T
      採択域    |  棄却域
```

`![image-1722173153823.jpg8637805806235736784.jpg](../images/inferential-statistics-image-1722173153823-jpg8637805806235736784.jpg)`

### Two-tailed test

```text
                 t
                 v
  =======+-----------+======> T
  棄却域 |   採択域  | 棄却域
```

```text
     t
     v
  =======+-----------+======> T

                 or

                         t
                         v
  =======+-----------+======> T
  棄却域 |   採択域  | 棄却域
```

`![image-1722173171354.jpg4612772565458577062.jpg](../images/inferential-statistics-image-1722173171354-jpg4612772565458577062.jpg)`

`![Screenshot 2024-07-28 at 21.39.52.png](../images/inferential-statistics-screenshot-2024-07-28-at-21-39-52.png)`

`![Screenshot 2024-07-28 at 21.40.03.png](../images/inferential-statistics-screenshot-2024-07-28-at-21-40-03.png)`

`![Screenshot 2024-07-28 at 21.40.13.png](../images/inferential-statistics-screenshot-2024-07-28-at-21-40-13.png)`

`![Screenshot 2024-07-28 at 21.40.41.png](../images/inferential-statistics-screenshot-2024-07-28-at-21-40-41.png)`

`![Screenshot 2024-07-28 at 21.40.55.png](../images/inferential-statistics-screenshot-2024-07-28-at-21-40-55.png)`

`![Screenshot 2024-07-28 at 21.41.17.png](../images/inferential-statistics-screenshot-2024-07-28-at-21-41-17.png)`

---

# Normality

データが正規分布に従うか否か

# 調べ方

### グラフを用いる

視覚に頼るので、厳密な定義はない。

**ヒストグラム**

**Q-Q plot**

データと正規分布のQ-Q plotが直線に並んだら正規分布。

### 仮説検定を用いる

・帰無仮説：データの母集団が正規分布に従う

・対立仮説：データの母集団が正規分布に従わない

## [EXP]Statistics and Math

フェルミ推定・ケース問題・統計学の美しい有機的繋がりコンサル就活は知的で面白い

# 内面

データセットの**平均**（期待値）と**分散**（標準偏差）と、確率変数のそれらはやや異なるもの。FrequentismとBeyesianismの関係と同じ？

### Statistics of Datasets vs Theoretical Statistics of Random Variables:

- **Mean and Variance of Datasets:** These are calculated based on the actual values obtained from the data. They are sometimes referred to as "sample mean" and "sample variance."
- **Expected Value and Variance of Random Variables:** These are theoretical values defined based on the probability distribution. They are sometimes referred to as "population mean" and "population variance."

The sample mean and sample variance are considered estimators of the expected value and variance of random variables, but due to the finiteness of the sample data, they may not completely match the population parameters.

### 2 Relationship between Frequentism and Bayesianism:

- **Frequentism:** Interprets probability based on long-term frequency. It considers the parameters of the population to be fixed and estimates these parameters from the data. For frequentists, parameters are constants and are estimated based on the data.
- **Bayesianism:** Interprets probability as a degree of subjective belief. It treats parameters themselves as random variables and updates the posterior distribution based on prior distribution and data. For Bayesians, parameters have uncertainty as beliefs about them change with the data.

### Data type

- Data type in computer science
    - Boolean
    - Integer
    - Float
    
    …
    
- Data type in algebra
    
    group, ring, field
    

尺度がもつ情報量のイメージ

| 尺度 | 情報 |
| --- | --- |
| 名義尺度 | 区別 |
| 順序尺度 | 区別 + 順序 |
| 間隔尺度 | 区別 + 順序 + 加減法 |
| 比例尺度 | 区別 + 順序 + 加減法 + 四則演算 |

```mermaid
flowchart TD
	DataNode[Data]
    DataNode --> QualitativeData[Qualitative Data]
    DataNode --> QuantitativeData[Quantitative Data]
    QualitativeData --> NominalScale[Nominal Scale]
    QualitativeData --> OrdinalScale[Ordinal Scale]
    QuantitativeData --> IntervalScale[Interval Scale]
    QuantitativeData --> RatioScale[Ratio Scale]
```

**Nominal**

- 性別
- 名前

**Ordinal**

- 1年生, 2年生, 3年生, …
- 

**Interval**

- 

**Ratio**

- 

## データも確率変数も、「中心」と「散らばり」を出す！

## Probability


Frequentism: Population parameterをInvariableとして扱う

### Descriptive

データの特徴を把握する

<-データの要約[統計量]/可視化[グラフ化]

<-データの加工・整理


### Inferential

標本から母集団の特徴を把握する


ベイズの定理

ベイズ理論の応用

母数、展開公式、

# 外面


`![Screenshot 2024-07-02 at 1.39.37.png](../images/exp-statistics-and-math-screenshot-2024-07-02-at-1-39-37.png)`

## Probability

# Combinatorics

Combinatorics is a branch of mathematics dealing with the study of finite or countable discrete structures. It encompasses a variety of topics and techniques used to solve problems related to counting, arrangement, and combination of objects. Here are some key concepts and areas within combinatorics:

### Counting Principles

1. **Basic Counting Principle**: If one event can occur in $m$ ways and a second event can occur independently of the first in $n$ ways, then the two events can occur in $m \times n$ ways.
2. **Permutations**: Arrangements of objects where order matters. For \(n\) distinct objects, the number of permutations is $n!$ (n factorial).
3. **Combinations**: Selections of objects where order does not matter. The number of ways to choose \(k\) objects from \(n\) without regard to order is given by the binomial coefficient $(\binom{n}{k} = \frac{n!}{k!(n-k)!})$.

### Advanced Counting Techniques

1. **Pigeonhole Principle**: If \(n\) items are put into \(m\) containers, with \(n > m\), then at least one container must contain more than one item.
2. **Inclusion-Exclusion Principle**: A method to calculate the cardinality of the union of multiple sets by including the sizes of the sets and excluding the sizes of the intersections.
3. **Generating Functions**: Algebraic expressions (often power series) used to encode sequences and solve recurrence relations.

### Graph Theory

1. **Graphs**: Structures used to model pairwise relations between objects. A graph consists of vertices (nodes) and edges (lines connecting the nodes).
2. **Trees**: A special type of graph that is connected and acyclic. Used in data structures and algorithms.
3. **Planar Graphs**: Graphs that can be drawn on a plane without any edges crossing.

### Combinatorial Designs

1. **Block Designs**: Arrangements of elements into subsets (blocks) such that certain balance properties are satisfied.
2. **Latin Squares**: An \(n \times n\) array filled with \(n\) different symbols, each occurring exactly once in each row and column.

### Applications of Combinatorics

1. **Coding Theory**: Designing error-correcting codes to ensure data integrity in digital communications.
2. **Cryptography**: Creating secure communication protocols.
3. **Optimization**: Solving problems in operations research, such as the traveling salesman problem and network flow problems.

### Famous Problems in Combinatorics

1. **The Four Color Theorem**: Every planar map can be colored with at most four colors such that no two adjacent regions share the same color.
2. **Ramsey Theory**: Studies conditions under which order must appear in large enough structures.
3. **Erdős–Ko–Rado Theorem**: Concerns the maximum size of a family of subsets of a finite set such that every two subsets intersect.

Combinatorics is a vast and rich field with connections to many other areas of mathematics and science. It provides powerful tools and techniques for solving a wide range of problems.

つまり$E(X)$と$V(X)$は並列ではなく、E(X)の方が重要なデータである。実際に$V(X)$には$E(X)$を2つの意味で用いる（）。

$E(X)$の例

$V(X)$の例

# Two fundamental concepts of probability

以下のどちらの解釈でも、確率の値を一意に定めることはできない。

## Frequentism

繰り返しが可能な試行の結果。無限回試行する必要がある（不可能）

## Bayesian

- 全ての確率分布関数において、分散・期待値・関数を出せるように！
    
    **分散の導出の大枠**
    
    **期待値の導出の大枠**
    
    **関数の導出の大枠**
    
    x-axisとy-axisが何を表すかは押さえておく。そこからどういう関数か考えたら導出できる。
    

### 1 Bernoulli Distribution

The PMF (Probability Mass Function) represents the probability of an event occurring in a single trial.

### 2 Binomial Distribution

The PMF (Probability Mass Function) represents the probability of an event occurring $k$ times in $n$ trials.

$$
f(x) = {1 \over \sqrt{2\pi}} \exp\left( -{x^2 \over 2} \right)
$$

# Probability=f(Probability distribution, random variable)

確率論は、この関係と、このequationの構成要素3つで成り立っている。

どちらも、「確率は0以上である」「確率は全てを足すと1になる」という意味。

1. Graph
    1. X-axis
    2. Y-axis
2. Expectation(Mean)
3. Variance, Standard deviation $\sigma$

|  | **Discrete** | **Continuous** |
| --- | --- | --- |
| Probability | $p_{k}$ | $P(a\leq X \leq b)=\int _{a}^{b}f(x)dx$ |
| PDF | 確率変数と確率の対応表として与えられる
PMF(Probability mass ) | 関数によって与えられる
PDF/PCF |
| Probability value | とりうるvariableひとつひとつに確率が対応しているvariable
$x_{k}$ | 0.0000…から1.0000…の間の全ての実数から選択した範囲$X$
$a\leq X \leq b$ |

|  | **Discrete** | **Continuous** |
| --- | --- | --- |
| X-axis | $x_{k}$ | $x$ |
| Y-axis | $p_{k}$ | $f(x)$ |

|  | **Discrete** | **Continuous** |
| --- | --- | --- |
| Expected value $E(X)$ | $\sum\limits^{n}_{1} x_{k}\times p_{k}$ | $\int^{\infty}_{\infty}xf(x)dx$ |
| Media $\mu$ | $\frac{1}{n}\sum\limits_{1}^{n}p_{k}$ | $\mu = E(X)$ |
| Variance $V(X)$  | $\sum\limits_{i=1}^{N}(x_{i}-\mu)^{2}\times p_{k}$ | $\int^{\infty}_{-\infty}(x-\mu)^{2}f(x)dx$ |
| 標準偏差 $\sigma$ | $\sqrt{V(X)}$ | $\sqrt{V(X)}$ |

## Discrete

1. $p_{k}\geq0$ 
2. $\sum ^{n}_{1}p_{k}=1$(This indicates that this is a PMF(Probability Mass Function))

<aside>
全ての$k$に関して、$p_{k}\leq 1$

</aside>

## Continuous

1. $f(x) \geq 0$
2. $\int ^{\infty}_{-\infty}f(x)dx=1$
    - 但し、以下を満たす。
        
        
        $f(x)=\begin{cases}
        1 & (0 \leq x \leq 1) \\
        0 & (-\infty<x<0,1<x<+\infty) \\
        \end{cases}$
        

<aside>
全ての$a, b$に関して、$\int\limits_{a}^{b}$$f(x)dx\leq1$

</aside>

- CDF(Cumulative Distribution Function)
    
    DEF: CDFは、関数$F$である。 $F(x)=P(X\geq x)=\int ^{x}_{-\infty}f(t)dt$
    
    - Theorem
        1. $a \leq b$ の時、$F(a)\leq F(b)$
        2. $F(–\infty)=0, F(+\infty)=1$
        3. $P(a\leq X \leq b)=F(b)-F(a)$
        4. CDF(Cumulative Density Function)を微分したらPDF(Probability Density Function)が出る。

```text
離散型確率分布（1変数）
├── ベルヌーイ分布
├── 二項分布
├── ポアソン分布
├── 幾何分布
└── 負の二項分布

連続型確率分布（1変数）
├── 正規分布
├── 指数分布
├── ガンマ分布
├── χ^2 分布
├── t 分布
├── F 分布
└── コーシー分布

離散型確率分布（2変数）
└── 多項分布

連続型確率分布（2変数）
└── 2次元正規分布
```

|  | Discrete | Continuous |
| --- | --- | --- |
|  | Binomial | Normal |
|  | Geometric | Exponential |
|  | Negative binomial | Gamma |
- Bernoulli distribution
- Binomial distribution
- Normal distribution
- Standard normal distribution
- Chi-squared distribution
- t-distribution
- F-distribution
- 

また、まずは定性的な記述を簡潔に行い、後に数式とその変形を用いた厳密な記述を行う。

## 定性的記述

**Bernoulli分布**

1回のtrialである事象が現れる確率を表すPMF(確率質量関数)である。

**二項分布**

$n$回のtrialである事象がk回現れる確率を表すPMF(確率質量関数)である。

正規分布

## Quantitive distribution (mathematical explanation and equation derivation)

説明の一貫性を持たせるため、Bernoulli分布と二項分布から説明を始める。その二つを含め、以下の順で確率分布が拡張・制約の追加をされるという体で議論を展開する。

The Probability Density Function (PDF) is used in continuous probability distributions, describing the likelihood of a random variable to take on a given value. On the other hand, the Probability Mass Function (PMF) is used in discrete probability distributions, giving the probability that a discrete random variable is exactly equal to some value.

Probability mass function

the Bernoulli distribution deals with the probability of success in a single trial, whereas the binomial distribution deals with the number of successes in multiple independent trials

Bernoulli distribution -> Binomial distribution -> Nomial distro -> $\chi^{2}$distro -> $t$distro -> $F$distro








random variable:起こり得る事象に変数を割り当てたもの

Bernoulli_結果が2つしかない(失敗or成功)


$$
n回のBernoulli試行をしてx回(x\in\mathbb{N},0\leqq x\leqq n)\\ 成功率p\\ とすると\\ 確率関数f(x)は\\ f(x)=\left\{\begin{matrix}{}_nC_x\cdot p^x(1-p)^{n-x}&(x\in\mathbb{Z},x\geqq0)\\0&(x\ne0,1,...,n)\end{matrix}\right.\\確率分布(確率変数と確率の対応)は、nとpによって一意に決まる。\\二項分布B(n,p)という。
$$

---

# binomial_distribution

$$
P(n, p)
$$

```text
P(X = k) = nCk p^k (1 - p)^(n - k)    (k = 0, 1, 2, ..., n)
```

---

# Binomial to Normal

# Binomial

## 0 Let $Bin(2n, \frac{1}{2})$

- How to write TeX of matrix
    
    $\text{Matrix of } m \times n
    \begin{pmatrix}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & a_{22} & \cdots & a_{2n} \\
    \vdots & \vdots & \ddots & \vdots \\
    a_{m1} & a_{m2} & \cdots & a_{mn}
    \end{pmatrix}$
    

### Function

- Why $(\frac{1}{2})^{2n}$?
    
    この式において、確率 $\frac{1}{2}$の累乗が2n乗になっている理由は、二項分布 $Bin(2n, \frac{1}{2})$ の一般的な形を理解することで説明できます。
    
    二項分布 $Bin(2n, \frac{1}{2})$ は、独立した \(2n\) 回の試行でそれぞれの成功確率が \(\frac{1}{2}\) の場合の成功の回数 \(k\) の分布です。
    
    この分布の確率質量関数（PMF）は次のように表されます：
    $P(X = k) = \binom{2n}{k} \left(\frac{1}{2}\right)^k \left(\frac{1}{2}\right)^{2n-k}$
    
    これを簡略化すると：
    
    $P(X = k) = \binom{2n}{k} \left(\frac{1}{2}\right)^{2n}$
    
    ここで、 $\left(\frac{1}{2}\right)^{2n}$は2n回の試行すべてが考慮されているため、すべての試行に対する成功と失敗の確率が含まれていることを表しています。従って、 $\left(\frac{1}{2}\right)$の累乗が $2n$乗になっているのです。
    

$$
P(X=k)=\begin{pmatrix}2n\\k\end{pmatrix}(\frac{1}{2})^{2n}\\ \text{where }k=0,1,2,\cdots,2n
$$

## 1 Make it continuous

$$
f(x)=\begin{pmatrix}2n\\n+k\end{pmatrix}\begin{pmatrix}\frac{1}{2}\end{pmatrix}^{2n}
\\{}\\
\text{when }\\{}k-\frac{1}{2}<x\le k+\frac{1}{2}\\k=-n,-n+1,\cdots,n-1,n
$$

ここで、$x$を標準化する。

## 2 Standardization(わる、ひく)

$$
V(X)=\frac{n}{2}\\{}\\ \sigma=\sqrt{\frac{n}{2}}
$$

### $V(X)$が1となるように変数を標準偏差で割る

### とはいえ合計面積1はキープする

$$
-\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}<x\le\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}
$$

$$
x = \frac{X - n}{\sqrt{\frac{n}{2}}}
$$

$x$の値が特定の範囲内にあるとき、その範囲に対応する$k$ の値が必ず存在します。

$$
-\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}<x\le\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}
$$

<aside>
**Standardization**

$x$軸に関して、平均を引いて標準偏差で割ることで、データを標準正規分布に従わせる操作。

これにより、二項分布の平均が0、分散が1となるように変換され、正規分布と比較しやすくなります。

</aside>

## $E(X)$$k$の全ての値から$n$を引く

左にnだけずらして、真ん中に向かって$\sqrt{\frac{n}{2}}$狭める

(0を中心に取り直す)

$$
P(X=k)=\begin{pmatrix}2n\\k\end{pmatrix}(\frac{1}{2})^{2n}\\ \text{where }k=-n,-n+1,\cdots,-1,0,1,\cdots,n-1,n
$$

## 3 $\lim\limits_{n\to \infty}$

# Standardized binomial

なぜ標準化？$n->\infty$しても、最大値が$0$になるから。

階段上の連続関数（微分不可能）

# Normal

---

# geometric_distribution

ベルヌーイ試行で、初めて成功するまでの試行回数Xが従う確率分布

---

# Normal Distribution(Gaussian Distribution)

# 

|  | 正規分布 | 標準正規分布 |
| --- | --- | --- |
| 確率密度関数 |  |  |
| 累積分布関数 |  |  |

---

# Normal to Chi-square

The derivation of the probability density function (PDF) for the chi-square distribution can be approached through several methods. Here is a concise derivation for a chi-square distribution with $k$ degrees of freedom:

### Derivation for One Degree of Freedom

1. **Start with a Standard Normal Distribution:**
Let $X$ be a random variable with a standard normal distribution, $X \sim N(0, 1)$. The PDF of $X$ is:
    
    $$
    \varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}
    $$
    
2. **Transformation to Chi-Square Distribution:**
Define $Y = X^2$. We need to find the PDF of $Y$. The cumulative distribution function (CDF) of $Y$ is:
    
    $$
    F_Y(y) = P(Y \leq y) = P(X^2 \leq y) = P(-\sqrt{y} \leq X \leq \sqrt{y})
    $$
    
    The PDF of $Y$ is the derivative of its CDF:
    
    $$
    f_Y(y) = \frac{d}{dy} F_Y(y) = \frac{d}{dy} \left( \int_{-\sqrt{y}}^{\sqrt{y}} \varphi(x) \, dx \right)
    $$
    
    By symmetry and properties of the normal distribution:
    
    $$
    f_Y(y) = \frac{d}{dy} \left( 2 \int_{0}^{\sqrt{y}} \frac{1}{\sqrt{2\pi}} e^{-x^2/2} \, dx \right)
    $$
    
    Using the chain rule:
    
    $$
    f_Y(y) = 2 \cdot \frac{1}{\sqrt{2\pi}} e^{-y/2} \cdot \frac{1}{2\sqrt{y}} = \frac{1}{\sqrt{2\pi y}} e^{-y/2}
    
    $$
    

### Generalization for $k$ Degrees of Freedom

1. **Sum of Squared Standard Normal Variables:**
Let $X_1, X_2, \ldots, X_k$ be independent standard normal random variables. Define:
    
    $$
    Y = \sum_{i=1}^{k} X_i^2
    $$
    
    This is a chi-square distribution with $k$ degrees of freedom, $Y \sim \chi^2(k)$.
    
2. **PDF of Chi-Square Distribution:**
The PDF of $Y$ is given by:
    
    $$
    f_Y(y) = \frac{1}{2^{k/2} \Gamma(k/2)} y^{k/2-1} e^{-y/2}
    $$
    
    where $\Gamma$ is the Gamma function.
    

Citations:
[1] [https://en.wikipedia.org/wiki/Proofs_related_to_chi-squared_distribution](https://en.wikipedia.org/wiki/Proofs_related_to_chi-squared_distribution)
[2] [https://statproofbook.github.io/P/chi2-pdf.html](https://statproofbook.github.io/P/chi2-pdf.html)
[3] [https://math.stackexchange.com/questions/71537/derivation-of-chi-squared-pdf-with-one-degree-of-freedom-from-normal-distributio](https://math.stackexchange.com/questions/71537/derivation-of-chi-squared-pdf-with-one-degree-of-freedom-from-normal-distributio)
[4] [https://www.westga.edu/academics/research/vrc/assets/docs/ChiSquareTest_LectureNotes.pdf](https://www.westga.edu/academics/research/vrc/assets/docs/ChiSquareTest_LectureNotes.pdf)
[5] [https://www.researchgate.net/publication/335206303_Chi-Square_Distribution_New_Derivations_and_Environmental_Application](https://www.researchgate.net/publication/335206303_Chi-Square_Distribution_New_Derivations_and_Environmental_Application)
