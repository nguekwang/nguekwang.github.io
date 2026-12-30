---
title: 条件分岐
genre: programming
---

# 1 真の条件に対してのみ処理を定義する

条件が偽であっても、例外は発生しない。

```mermaid
graph LR
    Start((Start))
    Condition{"if (condition)"}
    TrueBranch["Execute if block"]
    NoAction["Proceed to the next process without executing anything"]
    End((End))

    Start --> Condition
    Condition -- truthy --> TrueBranch
    Condition -- falsy --> NoAction
    TrueBranch --> End
    NoAction --> End
```

```jsx
if(){
	// Execute
}
```

# 2 真と偽の両方の条件に対して処理を定義する

```mermaid
graph LR
    Start((Start))
    Condition{"if (condition)"}
    TrueBranch["Execute <code>if</code> block"]
    FalseBranch["Execute <code>else</code> block"]
    End((End))

    Start --> Condition
    Condition -- truthy --> TrueBranch
    Condition -- falsy --> FalseBranch
    TrueBranch --> End
    FalseBranch --> End
```

記法

## 2.1 ブロック記法（標準の`if-else`）

```jsx
if(){
	// Process for `true`
} else {
	// Process for `false`
}
```

- 例
    
    ```jsx
    let perfectLang = "TypeScript";
    if(perfectLang === "TypeScript"){
    	console.log("You're correct.")
    } else {
    	console.log("You're wrong.")
    }
    ```
    

## 2.2 インライン記法（`if-else`の省略形）

```jsx
if()
	// Process for `true` (only 1 line)
else
	// Process for `false` (only 1 line)
	// Process executed always (Lines from the second onward are always executed regardless of the condition's boolean value.)
```

- 例
    
    ```jsx
    let perfectLang = "TypeScript";
    
    if(perfectLang === "TypeScript")
    	console.log("You're correct.");
    else
    	console.log("You're wrong.");
    ```
    

## 2.3 三項演算子


```jsx
let greeting = (perfectLang === "TypeScript") ? console.log("You're correct") : console.log("You're wrong");
```

- 例
    
    ```jsx
    let myFavoriteLanguage = "JavaScript";
    let useHotLanguage = myFavoriteLanguage === "JavaScript"?console.log("You're stupid."):console.log("You're correct.");
    console.log(useHotLanguage);
    
    // You're stupid.
    // undefined
    ```
    
- **1.2.4. 演算子を用いないif文**
    
    条件文がtruthyかfalsyかを確認する
    
    ```jsx
    let (condition){
      console.log("Truthy!");
    } else {
      console.log("Faulsy!");
    }
    ```
    

# 3 選択肢が3つ以上の条件分岐

```mermaid
graph LR
	s((Start))
	c1{"c1: Is it p1?"}
	c2{"c2: Is it p2?"}
	c3{"c3: Is it p3?"}
	c4{"c4: Is it p4?"}
	c5{"c5: Is it p5?"}
	e((End))
	
	s --> c1
	c1 -->|Yes| p1
	c1 -->|No| c2

	c2 -->|Yes| p2
	c2 -->|No| c3
	
	c3 -->|Yes| p3
	c3 -->|No| c4
	
	c4 -->|Yes| p4
	c4 -->|No| c5
	
	c5 -->|Yes| p5
	c5 -->|No| e
	
	p1 --> e
	p2 --> e
	p3 --> e
	p4 --> e
	p5 --> e
```

```mermaid
graph LR
    Start((Start))
    Condition1{"if (condition)"}
    Condition2{"else if (condition)"}
    TrueBranch1["Execute if block"]
    TrueBranch2["Execute else if block"]
    NoAction["Proceed to the next process without executing anything"]
    End((End))

    Start --> Condition1
    Condition1 -- truthy --> TrueBranch1
    Condition1 -- falsy --> Condition2
    Condition2 -- truthy --> TrueBranch2
    Condition2 -- falsy --> NoAction
    TrueBranch1 --> End
    TrueBranch2 --> End
    NoAction --> End

```

## 3.1 入れ子の`if-else`

```jsx
if(firstCondition){
	// Process for true
} else if(secondCondition) {
	// Process for true
}
```

末尾にさらに`else`タグを入れ子にすることができる。

```jsx
if(firstCondition){
	// Process for true
} else if(secondCondition) {
	// Process for true
} else {
	// Process for both false
}
```

さらに条件を追加することもできる。

さまざまな条件が並列になっているように見えるが、実際にはfalsyであった場合の処理ブロックの入れ子が続いているのである。

```jsx
if(firstCondition){
	// Process for true
} else if(secondCondition) {
	// Process for true
} else if(thirdCondition) {
	// Process for true
} else if(fourthCondition) {
	// Process for true
} else if(fifthCondition) {
	// Process for true
} else if(sixthCondition) {
	// Process for true
} else if(seventhCondition) {
	// Process for true
} else if(eighthCondition) {
	// Process for true
} else if(ninthCondition) {
	// Process for true	
} 
```

## 3.2 `switch`

### 3.2.1 厳密な`break`

```mermaid
graph LR
    S((Start))
    C1{"case1"}
    C2{"case2"}
    E1["Execute case1 block"]
    E2["Execute case2 block"]
    ED["Execute default block"]
    E((End))

    S --> C1
    C1 -- true --> E1
    C1 -- false --> C2
    E1 -- break --> E
    C2 -- true --> E2
    C2 -- false --> ED
    E2 -- break --> E
    ED --> E
```

```jsx
switch(myVariable){
  case "myValue1": // if(myVariable === "myValue1")
    // Process1
    break;
  case "myValue2": // if(myVariable === "myValue2")
    // Process2
    break;
  case "myValue3": // if(myVariable === "myValue3")
    // Process3
    break;
  
  ...
  
  case "myValueK": // if(myVariable === "myValueK")
    // ProcessK
    break;
  
  ...
  
  default "myValueN": // if(myVariable === "myValueN")
    // ProcessN
}
```

### 3.2.2 `break`なし（非推奨／フォールスルー）

```mermaid
graph LR
    S((Start))
    C1{"case1"}
    C2{"case2"}
    E1["Execute case1 block"]
    E2["Execute case2 block"]
    ED["Execute default block"]
    E((End))

    S --> C1
    C1 -- true --> E1
    C1 -- false --> C2
    E1 -- no break --> E2
    C2 -- true --> E2
    C2 -- false --> ED
    E2 -- no break --> ED
    ED --> E
```

```jsx
switch(myVariable){
  case "myValue1": // if(myVariable === "myValue1")
    // Process1
  case "myValue2": // if(myVariable === "myValue2")
    // Process2
  case "myValue3": // if(myVariable === "myValue3")
    // Process3
  
  ...
  
  case "myValueK": // if(myVariable === "myValueK")
    // ProcessK
  
  ...
  
  default "myValueN": // if(myVariable === "myValueN")
    // ProcessN
}
```
