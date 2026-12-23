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

## React Native App — Build & Deployment Guide

## 1 Setting Up the Development Environment

### 1.1 Install Node.js and npm

**Node.js**: a JavaScript runtime that is essential for running the tools needed for React Native development.

**npm (Node Package Manager)**: comes with Node.js and is used to install libraries and tools.

### 1.2 Install React Native CLI and Expo CLI

**React Native CLI**: the CLI for creating and managing React Native projects.

```bash
npm install -g react-native-cli
```

**Expo CLI**: another tool that simplifies the process of building React Native apps. It abstracts many of the configuration tasks, making it easier to get started.

```bash
npm install -g expo-cli
```

Choose Expo if you want a simpler setup, especially for prototyping or if you don't need heavy customization of native code. Use React Native CLI if you need more control over the native code.

### Step 3: Set Up IDE

Install an IDE such as **Visual Studio Code** or **IntelliJ IDEA**. These IDEs support React Native development with powerful features like code completion, linting, debugging, and version control integration.

### Step 4: Install Android Studio and Xcode

- Install **Android Studio** to set up an Android development environment: install the Android SDK, Android Virtual Device (AVD) for emulators, and configure your system's environment variables to point to the SDK path.
- Install **Xcode** for iOS development (available from the Mac App Store). Set up Xcode Command Line Tools and the iOS Simulator for testing.

### Step 5: Install and Configure Git

**Git** for version control. Initialize a Git repository for your project to track changes and collaborate with team members. Set up a repository on **GitHub** or **GitLab** for centralized version control.

### Step 6: Install Required Libraries and Tools

Install necessary packages like **React Navigation** for navigation and **Redux** for state management:

```bash
npm install @react-navigation/native react-redux redux
```

Set up additional tools like **Prettier** or **ESLint** for code formatting and linting.

### Step 7: Configure Environment Variables

Set up environment variables for API keys, backend URLs, and other configuration details. Create `.env` files and use packages like **dotenv** to manage these securely.

## 2 Front-End Development

### Step 1: Design the UI/UX

- Create wireframes and prototypes using tools like **Figma** or **Sketch**.
- Develop a style guide that defines color schemes, fonts, and UI components to maintain consistency across the app.

### Step 2: Build Reusable UI Components

- Create reusable components like `Header`, `Footer`, `Button`, `InputField`, etc., using **React Native**.
- Use libraries such as **React Native Paper** or **NativeBase** for pre-built UI components that align with platform-specific guidelines (Material Design for Android, Human Interface Guidelines for iOS).

### Step 3: Implement Navigation

Set up navigation using **React Navigation** or **React Native Navigation**: define navigation stacks, tabs, and drawer navigations; handle deep linking and navigation between screens.

### Step 4: Manage State

Implement state management using **Redux** or **React Context API**: define actions, reducers, and stores to manage the global state of the application. Utilize **Redux Thunk** or **Redux Saga** for asynchronous actions like API calls.

### Step 5: Integrate API Endpoints

Use **Axios** or **Fetch API** to make network requests to the backend. Create services or helper functions to handle CRUD operations and interact with the backend.

### Step 6: Implement Platform-Specific Code

Use **React Native's Platform module** to implement platform-specific code where necessary (e.g., different designs or functionality for iOS vs. Android). Write native modules in **Java/Kotlin** for Android and **Swift/Objective-C** for iOS for features that require deep integration with native APIs.

## 3 Back-End Development

### 3.1 Set Up the Server

Choose a backend framework like **Express.js** for **Node.js**:

```bash
npm install express
```

Set up the server with a basic structure, including middleware for handling requests, routing, and error handling.

### 3.2 Design and Implement the API

Define RESTful API endpoints (e.g., `/users`, `/trips`, `/bookings`) to handle different operations. Implement routes and controllers to handle CRUD operations, such as:

```javascript
app.get('/users', userController.getAllUsers);
app.post('/users', userController.createUser);
```

### 3.3 Set Up the Database

- **MongoDB Atlas** for NoSQL data storage
- **AWS RDS (PostgreSQL)** for relational data storage

Install **Mongoose** for MongoDB:

```bash
npm install mongoose
```

Define data schemas and models for entities like `User`, `Trip`, and `Booking`.

### 3.4 Implement Authentication and Authorization

Use **Firebase Authentication** for managing user authentication or implement custom authentication using **JWT (JSON Web Tokens)**. Secure endpoints with middleware to check for valid JWT tokens or Firebase authentication status.

### 3.5 Integrate AI/ML Models

Develop AI/ML models in **Python** using **TensorFlow** or **PyTorch**. Deploy models on **AWS Lambda** for scalability and low latency. Integrate the models with backend API endpoints to provide real-time recommendations or predictions.

### 3.6 Optimize for Performance and Scalability

Implement caching strategies using **Redis** or **Memcached**. Optimize database queries and indexing for fast data retrieval. Set up **AWS Auto Scaling** groups to handle increased traffic loads.

## 4 Integration and Testing

### 4.1 Write Unit Tests

Use **Jest** to write unit tests for individual components, utilities, and functions in both front-end and back-end code. Aim for high test coverage.

### 4.2 Perform Integration Testing

Use **Cypress** or **Appium** for integration and end-to-end testing to verify that different modules (e.g., front-end to back-end) work together correctly. Test scenarios such as user registration, login, data fetching, and user interactions.

### 4.3 Perform Manual Testing

Conduct manual testing on multiple devices and platforms (both iOS and Android) to identify issues that automated tests might miss. Use **BrowserStack** or physical devices for cross-device compatibility testing.

### 4.4 Monitor Performance

Use **Firebase Performance Monitoring** to identify performance bottlenecks in the front end. Utilize **AWS CloudWatch** for backend performance metrics such as response time, server load, and error rates.

### 4.5 Conduct Security Testing

Perform penetration testing and vulnerability assessments using tools like **OWASP ZAP** or **Burp Suite**. Ensure secure handling of sensitive data and verify that security best practices are followed.

## 5 Deployment

### 5.1 Prepare for Deployment

Configure the app for production build in **React Native**:

```bash
npx react-native run-android --variant=release
npx react-native run-ios --configuration Release
```

Set up production build configurations for both Android and iOS in **Android Studio** and **Xcode**.

### 5.2 Deploy the Front-End App

Use **Fastlane** to automate the deployment process to the **Google Play Store** and **Apple App Store**: configure `Fastfile` for Android and iOS deployment, including signing, screenshots, and metadata. Run the deployment commands to upload the app builds to the respective stores.

### 5.3 Deploy the Backend

Deploy the backend server to **AWS EC2** or **AWS Elastic Beanstalk** for easier scaling and management. Use **AWS RDS** to set up the database and ensure it is properly configured for production.
