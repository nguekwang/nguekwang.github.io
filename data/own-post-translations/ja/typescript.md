---
title: TypeScript
---

[型構文を備えたJavaScript。](https://www.typescriptlang.org/)

[TypeScriptの型一覧と使用方法まとめ - Qiita](https://qiita.com/atukan0930/items/d03899afe5b25a3d66fd)

`![Untitled](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/29bd6adc-f9ca-43c4-a558-e8d4f5c4ecf1/Untitled.png)`

ドキュメント、ハンドブック

- JSで型を表示する
    
    `typeof`演算子（`typeof` operator）
    

### ハンドブック

- （TypeScriptハンドブック）

[ドキュメント - 基礎](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)

上記の記事を読むと、静的型付けの重要性が理解できる。

### : [type_name]

- プリミティブ
    
    `string`
    
    `number`
    
    `boolean`：`true`と`false`
    
    JSには、整数を表す特別な実行時値がない。
    
    浮動小数点値かBigIntegers
    
    `int`や`float`に相当するものはない。
    
- `any`
    
    
- 配列
    
    
- any
    - [noImplicitAny](https://www.typescriptlang.org/#noimplicitany)

[変数の型注釈](https://www.typescriptlang.org/#type-annotations-on-variables)

- 関数
    
    <aside>
     TSでは、入出力の型を指定できる。
    
    </aside>
    
    **入力（パラメーター）**
    
    ```tsx
    function greet(name: string) {
      console.log("Hello, " + name.toUpperCase() + "!!");
    }
    
    /* Even if you don’t have type annotations on your parameters, TypeScript will still check that you passed the right number of arguments.
    ```
    
    **出力（戻り値）**
    
    ```python
    function getFavoriteNumber(): number {
      return 26;
    }
    ```
    
    <aside>
    <img src="/icons/computer-chip_lightgray.svg" alt="/icons/computer-chip_lightgray.svg" width="40px" /> TypeScriptは`return`文に基づいて関数の戻り値の型を推論するため、通常、戻り値の型注釈は必要ない。
    
    </aside>
    
    ### そもそもJSの関数の種類がよくわかっていない
    
    **IIFE（無名関数）、自己実行無名関数**
    
    ```tsx
    const names = ["Alice", "Bob", "Eve"];
     
    // Contextual typing for function - parameter s inferred to have type string
    names.forEach(function (s) {
      console.log(s.toUpperCase());
    });
     
    // Contextual typing also applies to arrow functions
    names.forEach((s) => {
      console.log(s.toUpperCase());
    });
    ```
    
    ```jsx
    const names = ["Alice", "Bob", "Eve"];
    
    // Contextual typing for function - parameter s inferred to have type string
    names.forEach(function (s) {
      console.log(s.toUpperCase());
    });
    
    // Contextual typing also applies to arrow functions
    names.forEach((s) => {
      console.log(s.toUpperCase());
    });
    ```
    
- [オブジェクト型](https://www.typescriptlang.org/#object-types)
    - [オプショナルプロパティ](https://www.typescriptlang.org/#optional-properties)
- [ユニオン型](https://www.typescriptlang.org/#union-types)
    - [ユニオン型の定義](https://www.typescriptlang.org/#defining-a-union-type)
    - [ユニオン型の扱い方](https://www.typescriptlang.org/#working-with-union-types)
- [型エイリアス](https://www.typescriptlang.org/#type-aliases)
- [インターフェース](https://www.typescriptlang.org/#interfaces)
- [型エイリアスとインターフェースの違い](https://www.typescriptlang.org/#differences-between-type-aliases-and-interfaces)
- [型アサーション](https://www.typescriptlang.org/#type-assertions)
- [リテラル型](https://www.typescriptlang.org/#literal-types)
    - [リテラル推論](https://www.typescriptlang.org/#literal-inference)
- [nullとundefined](https://www.typescriptlang.org/#null-and-undefined)
    - [strictNullChecksが無効の場合](https://www.typescriptlang.org/#strictnullchecks-off)
    - [strictNullChecksが有効の場合](https://www.typescriptlang.org/#strictnullchecks-on)
    - [非nullアサーション演算子（後置!）](https://www.typescriptlang.org/#non-null-assertion-operator-postfix-)
- [列挙型](https://www.typescriptlang.org/#enums)
- [あまり使われないプリミティブ](https://www.typescriptlang.org/#less-common-primitives)

- [型の絞り込み](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- [関数の詳細](https://www.typescriptlang.org/docs/handbook/2/functions.html)
- [オブジェクト型](https://www.typescriptlang.org/docs/handbook/2/objects.html)
- 型操作
- [型から型を作成する](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html)[ジェネリクス](https://www.typescriptlang.org/docs/handbook/2/generics.html)[keyof型演算子](https://www.typescriptlang.org/docs/handbook/2/keyof-types.html)[typeof型演算子](https://www.typescriptlang.org/docs/handbook/2/typeof-types.html)[インデックスアクセス型](https://www.typescriptlang.org/docs/handbook/2/indexed-access-types.html)[条件型](https://www.typescriptlang.org/docs/handbook/2/conditional-types.html)[マップ型](https://www.typescriptlang.org/docs/handbook/2/mapped-types.html)[テンプレートリテラル型](https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html)
- [クラス](https://www.typescriptlang.org/docs/handbook/2/classes.html)
- [モジュール](https://www.typescriptlang.org/docs/handbook/2/modules.html)

### リファレンス

詳細なリファレンス資料。

- [ユーティリティ型](https://www.typescriptlang.org/docs/handbook/utility-types.html)
- [チートシート](https://www.typescriptlang.org/cheatsheets)
- [デコレーター](https://www.typescriptlang.org/docs/handbook/decorators.html)
- [宣言のマージ](https://www.typescriptlang.org/docs/handbook/declaration-merging.html)
- [列挙型](https://www.typescriptlang.org/docs/handbook/enums.html)
- [イテレーターとジェネレーター](https://www.typescriptlang.org/docs/handbook/iterators-and-generators.html)
- [JSX](https://www.typescriptlang.org/docs/handbook/jsx.html)
- [ミックスイン](https://www.typescriptlang.org/docs/handbook/mixins.html)
- [名前空間](https://www.typescriptlang.org/docs/handbook/namespaces.html)
- [名前空間とモジュール](https://www.typescriptlang.org/docs/handbook/namespaces-and-modules.html)
- [シンボル](https://www.typescriptlang.org/docs/handbook/symbols.html)
- [トリプルスラッシュ・ディレクティブ](https://www.typescriptlang.org/docs/handbook/triple-slash-directives.html)
- [型の互換性](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)
- [型推論](https://www.typescriptlang.org/docs/handbook/type-inference.html)
- [変数宣言](https://www.typescriptlang.org/docs/handbook/variable-declarations.html)
