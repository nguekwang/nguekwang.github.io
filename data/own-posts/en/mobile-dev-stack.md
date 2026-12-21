---
title: Mobile App Development — Tech Stack Overview
genre: programming
---

This page provides a structured overview of the technology stack used in mobile app development, covering native and cross-platform approaches across iOS and Android.

---

# Platform & Language

## iOS

**Primary languages:** Swift (current standard), Objective-C (legacy, still in active use)

**UI frameworks:**
- SwiftUI — declarative, first-party, introduced in iOS 13
- UIKit — imperative, mature, still dominant in production codebases

**Runtime:** AOT-compiled ARM64 binary. No JIT warmup. Fastest cold start among all approaches.

**Key constraints:**

- Distribution requires App Store review (Apple Developer Program)
- App Store Review Guideline 2.5.2 prohibits downloading and executing code at runtime (with a JS exception for frameworks like React Native)
- JVM cannot be bundled — pure Java is not viable on iOS

## Android

**Primary languages:** Kotlin (current standard), Java (legacy, fully compatible)

**UI frameworks:**

- Jetpack Compose — declarative, first-party, introduced in 2021
- XML Layouts + View system — imperative, still widely used

**Runtime:** DEX bytecode runs on ART (Android Runtime). AOT + JIT hybrid. Slightly slower cold start than native iOS.

**Key constraints:**

- Distribution via Google Play Store (or direct APK sideloading)
- Fewer restrictions on bundled runtimes compared to Apple — Lua, Python, JVM are viable

---

# Cross-Platform Approaches

<details>
<summary>React Native</summary>

**Language:** JavaScript / TypeScript

**Runtime:** Hermes (lightweight JS engine bundled with the app)

**UI rendering:** Bridges JS to native widgets — not a WebView. Actual `UIView` on iOS, `View` on Android.

**Architecture:**

- Old Architecture: JS <-> Bridge (JSON serialization) <-> Native — asynchronous, latency-prone
- New Architecture (JSI): JS <-> C++ direct call via JavaScript Interface — synchronous, bridge-free

**OTA updates:** Only the JS bundle can be updated over-the-air (e.g. via CodePush), bypassing App Store review. Native modules still require a full release.


</details>

<details>
<summary>Flutter</summary>

**Language:** Dart

**Runtime:** Dart AOT-compiled to ARM64. Does not use native UI widgets.

**UI rendering:** Skia / Impeller — custom rendering engine. Pixel-perfect consistency across platforms, but diverges from native look-and-feel by default.

**Trade-off:** High rendering performance, but integration with platform-specific SDKs requires writing platform channels in Swift/Kotlin.

</details>

<details>
<summary>Kotlin Multiplatform (KMP)</summary>

**Language:** Kotlin

**Approach:** Shares business logic (data layer, domain layer) in Kotlin/Native. UI is written natively per platform (SwiftUI on iOS, Compose on Android).

**Trade-off:** More code than Flutter/RN, but preserves full native UI fidelity and platform API access.

</details>

---

# Stack by Layer

| Layer                      | iOS (Native)              | Android (Native)  | React Native               |
| --------------------------- | --------------------------- | -------------------- | ----------------------------- |
| Language                   | Swift / Objective-C       | Kotlin / Java     | JavaScript / TypeScript    |
| UI Framework               | SwiftUI / UIKit           | Compose / XML     | Native widgets via JSI     |
| Runtime                    | AOT binary                | ART (DEX)         | Hermes                     |
| Push notifications         | APNs                      | FCM               | APNs + FCM (via RN module) |
| Local storage (secure)     | Keychain / Secure Enclave | Keystore          | RN Keychain (wrapper)      |
| Local storage (structured) | Core Data / SQLite        | Room / SQLite     | AsyncStorage / MMKV        |
| Network                    | URLSession                | OkHttp / Retrofit | fetch / axios              |
| Distribution               | App Store                 | Google Play       | App Store + Google Play    |

---

# Language Flexibility — What's Actually Possible

The constraint is not the language itself, but whether it can produce a binary the OS accepts.

- **iOS** requires an ARM64 Mach-O binary. Any language that compiles to this — Rust, Go, C++, C# (via NativeAOT), Kotlin/Native — can run on iOS. The App Store adds a second constraint: dynamically downloaded and executed code is prohibited (with a JS exception).
- **Android** requires DEX bytecode or an ARM64 native binary. JVM-based languages (Scala, Groovy, Clojure) compile to DEX natively. Non-JVM languages can target the NDK via C/C++ or Rust.

> In practice, "what language can I use" is answered by three filters: (1) does it compile to the right binary format, (2) does it pass App Store review, and (3) does a viable SDK / ecosystem exist for it.

---

# SDK Integration — Practical Notes


For teams using non-primary languages or cross-platform frameworks:

- **Flutter:** Write a Platform Channel in Swift/Kotlin that wraps the native SDK, then expose it to Dart.
- **React Native:** Write a Native Module (Old Arch) or Turbo Module (New Arch) wrapping the native SDK.
- **Kotlin Multiplatform:** Consume the Android SDK directly in the shared Kotlin layer; wrap the iOS SDK via `@ObjCInterop`.

This pattern is the standard approach when an SDK does not publish an official wrapper for your framework.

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

### 2 Objective-C (iOS Native)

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

### 3 Swift / SwiftUI (iOS Native)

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

### 4 Kotlin / Jetpack Compose (Android Native)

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

### Side-by-Side Comparison

| Aspect            | React Native         | Objective-C        | Swift                 | Kotlin                |
| ------------------- | ----------------------- | --------------------- | ------------------------ | ------------------------ |
| **Entry point**   | `index.js`           | `AppDelegate.m`    | `HelloWorldApp.swift` | `MainActivity.kt`     |
| **Main UI file**  | `App.js`             | `ViewController.m` | `ContentView.swift`   | `MainActivity.kt`     |
| **UI definition** | JSX                  | Storyboard + code  | SwiftUI DSL           | Composable functions  |
| **Config file**   | `package.json`       | `Info.plist`        | `Info.plist`           | `AndroidManifest.xml` |
| **Build tool**    | Metro + Gradle/Xcode | Xcode               | Xcode                  | Gradle                 |
