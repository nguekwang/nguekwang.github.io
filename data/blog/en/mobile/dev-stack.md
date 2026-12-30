---
title: モバイルアプリ開発――技術スタックの概要
genre: programming
---

# Goal

* モバイルアプリ開発で用いられる技術スタックを体系的に概観する

# Overview

* Native development vs Cross-platform development

## Native development

iOSとAndroidそれぞれのネイティブ方式の技術スタックを紹介する。
Development stack 

### iOS

* Languages: Swift(de facto standard), objective-c(legacy, but still actively used)
* UI framework: SwiftUI(declarative, first-party), UIKit(imperative, mature)
* Runtime: AOTコンパイルされたARM64バイナリ。JITのウォームアップは不要。全方式の中でコールドスタートが最も速い。
* Constraints:
- 配布にはApp Storeの審査が必要（Apple Developer Program）
- App Store審査ガイドライン2.5.2は、実行時にコードをダウンロードして実行することを禁止している（React Nativeのようなフレームワーク向けにJSの例外あり）
- JVMはバンドルできないため、純粋なJavaはiOSでは実用的でない

### Android

* Languages: Kotokin(current standard), Java(legacy)
* UI framework: Jetpack Compose(declarative, first-party introduced in 2021), XML layout + View system(imperative, the most-widely used)
* Runtime: DEX bytecode is executed on ART(Android Runtime), hyprid of AOT and JIT. コールドスタートはネイティブのiOSよりやや遅い。
* Constraints:

- Google Playストア経由で配布（またはAPKの直接サイドローディング）
- バンドルするランタイムに対する制約がAppleに比べて少なく、Lua、Python、JVMも実用可能

## Cross-platform development



**React Native**

* Languages: JavaScript, TypeScript
* Runtime: Hermes（アプリにバンドルされる軽量JSエンジン）

**UIレンダリング**：JSをネイティブウィジェットに橋渡しする（WebViewではない）。iOSでは実際の`UIView`、Androidでは`View`が用いられる。

**アーキテクチャ**：

- 旧アーキテクチャ：JS <-> Bridge（JSONシリアライズ） <-> ネイティブ。非同期であり、遅延が生じやすい
- 新アーキテクチャ（JSI）：JS <-> JavaScript Interfaceを介したC++の直接呼び出し。同期的であり、ブリッジを使用しない

**OTAアップデート**：OTA（無線）で更新できるのはJSバンドルのみであり（例：CodePush経由）、App Storeの審査を経ずに済む。ネイティブモジュールには引き続き完全なリリースが必要である。

**Flutter**

**言語**：Dart

**ランタイム**：DartをARM64へAOTコンパイルする。ネイティブUIウィジェットは使用しない。

**UIレンダリング**：Skia／Impeller（独自のレンダリングエンジン）。プラットフォーム間でピクセル単位の一貫性が得られるが、デフォルトではネイティブのルック・アンド・フィールから乖離する。

**トレードオフ**：レンダリング性能は高いが、プラットフォーム固有のSDKとの統合にはSwift／Kotlinでプラットフォームチャネルを記述する必要がある。


**Kotlin Multiplatform（KMP）**

**言語**：Kotlin

**方式**：ビジネスロジック（データ層、ドメイン層）をKotlin/Nativeで共有する。UIはプラットフォームごとにネイティブで記述する（iOSではSwiftUI、AndroidではCompose）。

**トレードオフ**：Flutter／RNよりもコード量は多くなるが、ネイティブUIの忠実性とプラットフォームAPIへのアクセスを完全に保持できる。


---

# レイヤー別のスタック

| レイヤー                      | iOS（ネイティブ）              | Android（ネイティブ）  | React Native               |
| --------------------------- | --------------------------- | -------------------- | ----------------------------- |
| 言語                   | Swift／Objective-C       | Kotlin／Java     | JavaScript／TypeScript    |
| UIフレームワーク               | SwiftUI／UIKit           | Compose／XML     | JSI経由のネイティブウィジェット     |
| ランタイム                    | AOTバイナリ                | ART（DEX）         | Hermes                     |
| プッシュ通知         | APNs                      | FCM               | APNs＋FCM（RNモジュール経由） |
| ローカルストレージ（セキュア）     | Keychain／Secure Enclave | Keystore          | RN Keychain（ラッパー）      |
| ローカルストレージ（構造化） | Core Data／SQLite        | Room／SQLite     | AsyncStorage／MMKV        |
| ネットワーク                    | URLSession                | OkHttp／Retrofit | fetch／axios              |
| 配布               | App Store                 | Google Play       | App Store＋Google Play    |

---

# 言語の柔軟性――実際に何が可能か

制約となるのは言語そのものではなく、OSが受け付けるバイナリを生成できるかどうかである。

- **iOS**はARM64のMach-Oバイナリを必要とする。これにコンパイルできる言語であれば、Rust、Go、C++、C#（NativeAOT経由）、Kotlin/NativeのいずれもiOS上で動作し得る。App Storeはさらに第二の制約を課しており、動的にダウンロードされ実行されるコードは禁止されている（JSの例外あり）。
- **Android**はDEXバイトコードまたはARM64ネイティブバイナリを必要とする。JVMベースの言語（Scala、Groovy、Clojure）はネイティブにDEXへコンパイルされる。JVM以外の言語は、C/C++またはRustを介してNDKをターゲットにできる。

> 実際には、「どの言語を使えるか」という問いには三つのフィルターによって答えが出る。すなわち、（1）適切なバイナリ形式にコンパイルできるか、（2）App Storeの審査を通過するか、（3）実用的なSDK／エコシステムが存在するか、である。

# SDK統合――実践上の注意点

主要言語以外の言語やクロスプラットフォームフレームワークを使用するチーム向け：

- **Flutter**：ネイティブSDKをラップするPlatform ChannelをSwift／Kotlinで記述し、それをDartに公開する。
- **React Native**：ネイティブSDKをラップするNative Module（旧アーキテクチャ）またはTurbo Module（新アーキテクチャ）を記述する。
- **Kotlin Multiplatform**：共有Kotlin層でAndroid SDKを直接利用し、iOS SDKは`@ObjCInterop`を介してラップする。

このパターンは、使用しているフレームワーク向けの公式ラッパーをSDKが公開していない場合の標準的な方式である。

### 1 React Native

```plain text
HelloWorld/
├── android/                  # Android native project
├── ios/                      # iOS native project
├── node_modules/             # Dependencies
├── src/
│   └── App.js                # Main component (Hello World here)
├── index.js                  # Entry point
├── package.json              # JS dependencies & scripts
└── metro.config.js           # Metro bundler config
```

**App.js**

```javascript
import { View, Text } from 'react-native';

export default function App() {
  return (
    <View>
      <Text>Hello World</Text>
    </View>
  );
}
```

---

### 2 Objective-C（iOSネイティブ）

```plain text
HelloWorld/
├── HelloWorld/
│   ├── AppDelegate.h         # App lifecycle header
│   ├── AppDelegate.m         # App lifecycle implementation
│   ├── ViewController.h      # View controller header
│   ├── ViewController.m      # View controller (Hello World here)
│   ├── Main.storyboard       # UI layout
│   └── Info.plist            # App configuration
├── HelloWorld.xcodeproj/     # Xcode project file
└── HelloWorldTests/          # Unit tests
```

**ViewController.m**

```objective-c
#import "ViewController.h"

@implementation ViewController
- (void)viewDidLoad {
    [super viewDidLoad];

    UILabel *label = [[UILabel alloc] initWithFrame:self.view.bounds];
    label.text = @"Hello World";
    label.textAlignment = NSTextAlignmentCenter;
    [self.view addSubview:label];
}
@end
```

---

### 3 Swift／SwiftUI（iOSネイティブ）

```plain text
HelloWorld/
├── HelloWorld/
│   ├── HelloWorldApp.swift   # App entry point
│   ├── ContentView.swift     # Main view (Hello World here)
│   ├── Assets.xcassets/      # Images, colors
│   └── Info.plist            # App configuration
├── HelloWorld.xcodeproj/     # Xcode project file
└── HelloWorldTests/          # Unit tests
```

**ContentView.swift**

```swift
import SwiftUI

struct ContentView: View {
    var body: some View {
        Text("Hello World")
    }
}
```

---

### 4 Kotlin／Jetpack Compose（Androidネイティブ）

```plain text
HelloWorld/
├── app/
│   ├── src/
│   │   └── main/
│   │       ├── java/com/example/helloworld/
│   │       │   └── MainActivity.kt     # Main activity (Hello World here)
│   │       ├── res/
│   │       │   └── values/
│   │       │       └── strings.xml     # String resources
│   │       └── AndroidManifest.xml     # App configuration
│   └── build.gradle                    # App-level build config
├── build.gradle                        # Project-level build config
└── settings.gradle                     # Project settings
```

**MainActivity.kt**

```kotlin
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            Text(text = "Hello World")
        }
    }
}
```

---

### 比較一覧

| 観点            | React Native         | Objective-C        | Swift                 | Kotlin                |
| ------------------- | ----------------------- | --------------------- | ------------------------ | ------------------------ |
| **エントリーポイント**   | `index.js`           | `AppDelegate.m`    | `HelloWorldApp.swift` | `MainActivity.kt`     |
| **メインUIファイル**  | `App.js`             | `ViewController.m` | `ContentView.swift`   | `MainActivity.kt`     |
| **UI定義** | JSX                  | Storyboard＋コード  | SwiftUI DSL           | Composable関数  |
| **設定ファイル**   | `package.json`       | `Info.plist`        | `Info.plist`           | `AndroidManifest.xml` |
| **ビルドツール**    | Metro＋Gradle／Xcode | Xcode               | Xcode                  | Gradle                 |

