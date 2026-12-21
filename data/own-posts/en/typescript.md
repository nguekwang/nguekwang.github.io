---
title: typescript
genre: programming
---

[JavaScript With Syntax For Types.](https://www.typescriptlang.org/)

[TypeScriptの型一覧と使用方法まとめ - Qiita](https://qiita.com/atukan0930/items/d03899afe5b25a3d66fd)

`![Untitled](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/29bd6adc-f9ca-43c4-a558-e8d4f5c4ecf1/Untitled.png)`

Docs, Handbook

- show type in js
    
    `typeof`operator(`typeof`演算子)
    

### Handbook

- (The TypeScript Handbook)

[Documentation - The Basics](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)

Reading the above article, you’ll realize the importance of static typing.

### : [type_name]

- primitives
    
    `string`
    
    `number`
    
    `boolean`: `true` and `false`
    
    in js, 整数を表す特別な実行時値がない。
    
    浮動小数点値か BigIntegers
    
    `int`や`float`に相当するものはない。
    
- `any`
    
    
- arrays
    
    
- any
    - [noImplicitAny](https://www.typescriptlang.org/#noimplicitany)

[Type Annotations on Variables](https://www.typescriptlang.org/#type-annotations-on-variables)

- Functions
    
    <aside>
     in ts, i/o type can be specified.
    
    </aside>
    
    **input(parameter)**
    
    ```tsx
    function greet(name: string) {
      console.log("Hello, " + name.toUpperCase() + "!!");
    }
    
    /* Even if you don’t have type annotations on your parameters, TypeScript will still check that you passed the right number of arguments.
    ```
    
    **output(return)**
    
    ```python
    function getFavoriteNumber(): number {
      return 26;
    }
    ```
    
    <aside>
    <img src="/icons/computer-chip_lightgray.svg" alt="/icons/computer-chip_lightgray.svg" width="40px" /> you usually don’t need a return type annotation because TypeScript will infer the function’s return type based on its `return` statements.
    
    </aside>
    
    ### そもそもjsの関数の種類がよくわかってない
    
    **IIFE(annonymous_function), Self-Executing Anonymous Function**
    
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
    
- [Object Types](https://www.typescriptlang.org/#object-types)
    - [Optional Properties](https://www.typescriptlang.org/#optional-properties)
- [Union Types](https://www.typescriptlang.org/#union-types)
    - [Defining a Union Type](https://www.typescriptlang.org/#defining-a-union-type)
    - [Working with Union Types](https://www.typescriptlang.org/#working-with-union-types)
- [Type Aliases](https://www.typescriptlang.org/#type-aliases)
- [Interfaces](https://www.typescriptlang.org/#interfaces)
- [Differences Between Type Aliases and Interfaces](https://www.typescriptlang.org/#differences-between-type-aliases-and-interfaces)
- [Type Assertions](https://www.typescriptlang.org/#type-assertions)
- [Literal Types](https://www.typescriptlang.org/#literal-types)
    - [Literal Inference](https://www.typescriptlang.org/#literal-inference)
- [null and undefined](https://www.typescriptlang.org/#null-and-undefined)
    - [strictNullChecks off](https://www.typescriptlang.org/#strictnullchecks-off)
    - [strictNullChecks on](https://www.typescriptlang.org/#strictnullchecks-on)
    - [Non-null Assertion Operator (Postfix !)](https://www.typescriptlang.org/#non-null-assertion-operator-postfix-)
- [Enums](https://www.typescriptlang.org/#enums)
- [Less Common Primitives](https://www.typescriptlang.org/#less-common-primitives)

- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html)
- [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html)
- Type Manipulation
- [Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html)[Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html)[Keyof Type Operator](https://www.typescriptlang.org/docs/handbook/2/keyof-types.html)[Typeof Type Operator](https://www.typescriptlang.org/docs/handbook/2/typeof-types.html)[Indexed Access Types](https://www.typescriptlang.org/docs/handbook/2/indexed-access-types.html)[Conditional Types](https://www.typescriptlang.org/docs/handbook/2/conditional-types.html)[Mapped Types](https://www.typescriptlang.org/docs/handbook/2/mapped-types.html)[Template Literal Types](https://www.typescriptlang.org/docs/handbook/2/template-literal-types.html)
- [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html)
- [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html)

### Reference

Deep dive reference materials.

- [Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html)
- [Cheat Sheets](https://www.typescriptlang.org/cheatsheets)
- [Decorators](https://www.typescriptlang.org/docs/handbook/decorators.html)
- [Declaration Merging](https://www.typescriptlang.org/docs/handbook/declaration-merging.html)
- [Enums](https://www.typescriptlang.org/docs/handbook/enums.html)
- [Iterators and Generators](https://www.typescriptlang.org/docs/handbook/iterators-and-generators.html)
- [JSX](https://www.typescriptlang.org/docs/handbook/jsx.html)
- [Mixins](https://www.typescriptlang.org/docs/handbook/mixins.html)
- [Namespaces](https://www.typescriptlang.org/docs/handbook/namespaces.html)
- [Namespaces and Modules](https://www.typescriptlang.org/docs/handbook/namespaces-and-modules.html)
- [Symbols](https://www.typescriptlang.org/docs/handbook/symbols.html)
- [Triple-Slash Directives](https://www.typescriptlang.org/docs/handbook/triple-slash-directives.html)
- [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)
- [Type Inference](https://www.typescriptlang.org/docs/handbook/type-inference.html)
- [Variable Declaration](https://www.typescriptlang.org/docs/handbook/variable-declarations.html)
