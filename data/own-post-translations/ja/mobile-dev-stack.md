---
title: モバイルアプリ開発――技術スタックの概要
---

本ページでは、モバイルアプリ開発で用いられる技術スタックを体系的に概観し、iOSおよびAndroidにおけるネイティブ方式とクロスプラットフォーム方式を扱う。

---

# プラットフォームと言語

## iOS

**主要言語**：Swift（現在の標準）、Objective-C（レガシーであるが、現在も活発に使用されている）

**UIフレームワーク**：
- SwiftUI：宣言型、ファーストパーティ、iOS 13で導入
- UIKit：命令型、成熟しており、本番環境のコードベースでは現在も主流

**ランタイム**：AOTコンパイルされたARM64バイナリ。JITのウォームアップは不要。全方式の中でコールドスタートが最も速い。

**主な制約**：

- 配布にはApp Storeの審査が必要（Apple Developer Program）
- App Store審査ガイドライン2.5.2は、実行時にコードをダウンロードして実行することを禁止している（React Nativeのようなフレームワーク向けにJSの例外あり）
- JVMはバンドルできないため、純粋なJavaはiOSでは実用的でない

## Android

**主要言語**：Kotlin（現在の標準）、Java（レガシー、完全な互換性あり）

**UIフレームワーク**：

- Jetpack Compose：宣言型、ファーストパーティ、2021年に導入
- XMLレイアウト＋Viewシステム：命令型、現在も広く使用されている

**ランタイム**：DEXバイトコードがART（Android Runtime）上で実行される。AOTとJITのハイブリッド。コールドスタートはネイティブのiOSよりやや遅い。

**主な制約**：

- Google Playストア経由で配布（またはAPKの直接サイドローディング）
- バンドルするランタイムに対する制約がAppleに比べて少なく、Lua、Python、JVMも実用可能

---

# クロスプラットフォーム方式

<details>
<summary>React Native</summary>

**言語**：JavaScript／TypeScript

**ランタイム**：Hermes（アプリにバンドルされる軽量JSエンジン）

**UIレンダリング**：JSをネイティブウィジェットに橋渡しする（WebViewではない）。iOSでは実際の`UIView`、Androidでは`View`が用いられる。

**アーキテクチャ**：

- 旧アーキテクチャ：JS <-> Bridge（JSONシリアライズ） <-> ネイティブ。非同期であり、遅延が生じやすい
- 新アーキテクチャ（JSI）：JS <-> JavaScript Interfaceを介したC++の直接呼び出し。同期的であり、ブリッジを使用しない

**OTAアップデート**：OTA（無線）で更新できるのはJSバンドルのみであり（例：CodePush経由）、App Storeの審査を経ずに済む。ネイティブモジュールには引き続き完全なリリースが必要である。


</details>

<details>
<summary>Flutter</summary>

**言語**：Dart

**ランタイム**：DartをARM64へAOTコンパイルする。ネイティブUIウィジェットは使用しない。

**UIレンダリング**：Skia／Impeller（独自のレンダリングエンジン）。プラットフォーム間でピクセル単位の一貫性が得られるが、デフォルトではネイティブのルック・アンド・フィールから乖離する。

**トレードオフ**：レンダリング性能は高いが、プラットフォーム固有のSDKとの統合にはSwift／Kotlinでプラットフォームチャネルを記述する必要がある。

</details>

<details>
<summary>Kotlin Multiplatform（KMP）</summary>

**言語**：Kotlin

**方式**：ビジネスロジック（データ層、ドメイン層）をKotlin/Nativeで共有する。UIはプラットフォームごとにネイティブで記述する（iOSではSwiftUI、AndroidではCompose）。

**トレードオフ**：Flutter／RNよりもコード量は多くなるが、ネイティブUIの忠実性とプラットフォームAPIへのアクセスを完全に保持できる。

</details>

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

---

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

## React Nativeアプリ――ビルドおよびデプロイガイド

## 1 開発環境の構築

### 1.1 Node.jsとnpmのインストール

**Node.js**：React Native開発に必要なツールを実行するために不可欠なJavaScriptランタイム。

**npm（Node Package Manager）**：Node.jsに同梱されており、ライブラリやツールのインストールに用いられる。

### 1.2 React Native CLIとExpo CLIのインストール

**React Native CLI**：React Nativeプロジェクトの作成と管理のためのCLI。

```bash
npm install -g react-native-cli
```

**Expo CLI**：React Nativeアプリのビルド工程を簡素化するもう一つのツール。設定作業の多くを抽象化するため、導入が容易になる。

```bash
npm install -g expo-cli
```

より簡便なセットアップを望む場合、特にプロトタイピングを行う場合やネイティブコードの大幅なカスタマイズを必要としない場合はExpoを選択する。ネイティブコードをより細かく制御する必要がある場合はReact Native CLIを使用する。

### ステップ3：IDEの設定

**Visual Studio Code**や**IntelliJ IDEA**などのIDEをインストールする。これらのIDEは、コード補完、リンティング、デバッグ、バージョン管理との統合といった強力な機能によってReact Native開発を支援する。

### ステップ4：Android StudioとXcodeのインストール

- Android開発環境を構築するために**Android Studio**をインストールする。Android SDKとエミュレーター用のAndroid Virtual Device（AVD）をインストールし、SDKのパスを指すようにシステムの環境変数を設定する。
- iOS開発のために**Xcode**をインストールする（Mac App Storeから入手可能）。テスト用にXcode Command Line ToolsとiOS Simulatorを設定する。

### ステップ5：Gitのインストールと設定

バージョン管理には**Git**を用いる。プロジェクトのGitリポジトリを初期化し、変更を追跡してチームメンバーと共同作業を行う。集中型のバージョン管理のために、**GitHub**または**GitLab**上にリポジトリを用意する。

### ステップ6：必要なライブラリとツールのインストール

ナビゲーション用の**React Navigation**や状態管理用の**Redux**など、必要なパッケージをインストールする：

```bash
npm install @react-navigation/native react-redux redux
```

コードの整形とリンティングのために、**Prettier**や**ESLint**などの追加ツールを設定する。

### ステップ7：環境変数の設定

APIキー、バックエンドのURL、その他の設定情報のための環境変数を設定する。`.env`ファイルを作成し、**dotenv**などのパッケージを用いてこれらを安全に管理する。

## 2 フロントエンド開発

### ステップ1：UI/UXの設計

- **Figma**や**Sketch**などのツールを用いてワイヤーフレームとプロトタイプを作成する。
- アプリ全体の一貫性を保つため、配色、フォント、UIコンポーネントを定義するスタイルガイドを策定する。

### ステップ2：再利用可能なUIコンポーネントの構築

- **React Native**を用いて、`Header`、`Footer`、`Button`、`InputField`などの再利用可能なコンポーネントを作成する。
- プラットフォーム固有のガイドライン（AndroidではMaterial Design、iOSではHuman Interface Guidelines）に沿った既製のUIコンポーネントを利用するために、**React Native Paper**や**NativeBase**などのライブラリを使用する。

### ステップ3：ナビゲーションの実装

**React Navigation**または**React Native Navigation**を用いてナビゲーションを設定する。ナビゲーションスタック、タブ、ドロワーナビゲーションを定義し、ディープリンクと画面間の遷移を処理する。

### ステップ4：状態管理

**Redux**または**React Context API**を用いて状態管理を実装する。アプリケーションのグローバルな状態を管理するためのアクション、リデューサー、ストアを定義する。API呼び出しなどの非同期アクションには**Redux Thunk**または**Redux Saga**を利用する。

### ステップ5：APIエンドポイントの統合

**Axios**または**Fetch API**を用いてバックエンドへのネットワークリクエストを行う。CRUD操作を処理し、バックエンドとやり取りするためのサービスやヘルパー関数を作成する。

### ステップ6：プラットフォーム固有のコードの実装

必要に応じて、**React NativeのPlatformモジュール**を用いてプラットフォーム固有のコード（例：iOSとAndroidで異なるデザインや機能）を実装する。ネイティブAPIとの深い統合を必要とする機能については、Android向けには**Java／Kotlin**で、iOS向けには**Swift／Objective-C**でネイティブモジュールを記述する。

## 3 バックエンド開発

### 3.1 サーバーの構築

**Node.js**向けの**Express.js**などのバックエンドフレームワークを選択する：

```bash
npm install express
```

リクエスト処理、ルーティング、エラー処理のためのミドルウェアを含む基本構成でサーバーを構築する。

### 3.2 APIの設計と実装

さまざまな操作を処理するためのRESTful APIエンドポイント（例：`/users`、`/trips`、`/bookings`）を定義する。CRUD操作を処理するルートとコントローラーを、例えば次のように実装する：

```javascript
app.get('/users', userController.getAllUsers);
app.post('/users', userController.createUser);
```

### 3.3 データベースの構築

- NoSQLデータの保存には**MongoDB Atlas**
- リレーショナルデータの保存には**AWS RDS（PostgreSQL）**

MongoDB用に**Mongoose**をインストールする：

```bash
npm install mongoose
```

`User`、`Trip`、`Booking`などのエンティティに対するデータスキーマとモデルを定義する。

### 3.4 認証と認可の実装

ユーザー認証の管理には**Firebase Authentication**を使用するか、**JWT（JSON Web Tokens）**を用いて独自の認証を実装する。有効なJWTトークンまたはFirebaseの認証状態を確認するミドルウェアによってエンドポイントを保護する。

### 3.5 AI/MLモデルの統合

**TensorFlow**または**PyTorch**を用いて**Python**でAI/MLモデルを開発する。スケーラビリティと低遅延のため、モデルを**AWS Lambda**上にデプロイする。モデルをバックエンドのAPIエンドポイントと統合し、リアルタイムの推薦や予測を提供する。

### 3.6 性能とスケーラビリティの最適化

**Redis**または**Memcached**を用いてキャッシュ戦略を実装する。高速なデータ取得のため、データベースクエリとインデックスを最適化する。増加するトラフィック負荷に対応するため、**AWS Auto Scaling**グループを設定する。

## 4 統合とテスト

### 4.1 単体テストの作成

**Jest**を用いて、フロントエンドとバックエンドの両方のコードにおける個々のコンポーネント、ユーティリティ、関数の単体テストを作成する。高いテストカバレッジを目指す。

### 4.2 結合テストの実施

**Cypress**または**Appium**を用いて結合テストおよびエンドツーエンドテストを行い、異なるモジュール（例：フロントエンドとバックエンド）が正しく連携して動作することを検証する。ユーザー登録、ログイン、データ取得、ユーザー操作などのシナリオをテストする。

### 4.3 手動テストの実施

複数のデバイスとプラットフォーム（iOSとAndroidの両方）で手動テストを行い、自動テストでは見落とされる可能性のある問題を特定する。デバイス間の互換性テストには**BrowserStack**または実機を使用する。

### 4.4 性能の監視

**Firebase Performance Monitoring**を用いてフロントエンドの性能上のボトルネックを特定する。応答時間、サーバー負荷、エラー率などのバックエンドの性能指標には**AWS CloudWatch**を利用する。

### 4.5 セキュリティテストの実施

**OWASP ZAP**や**Burp Suite**などのツールを用いて、ペネトレーションテストと脆弱性評価を行う。機密データが安全に取り扱われることを確保し、セキュリティのベストプラクティスが遵守されていることを検証する。

## 5 デプロイ

### 5.1 デプロイの準備

**React Native**で本番ビルド用にアプリを設定する：

```bash
npx react-native run-android --variant=release
npx react-native run-ios --configuration Release
```

**Android Studio**と**Xcode**で、AndroidとiOSの両方の本番ビルド設定を行う。

### 5.2 フロントエンドアプリのデプロイ

**Fastlane**を用いて、**Google Playストア**および**Apple App Store**へのデプロイ工程を自動化する。署名、スクリーンショット、メタデータを含め、AndroidとiOSのデプロイ用に`Fastfile`を設定する。デプロイコマンドを実行し、アプリのビルドをそれぞれのストアにアップロードする。

### 5.3 バックエンドのデプロイ

スケーリングと管理を容易にするため、バックエンドサーバーを**AWS EC2**または**AWS Elastic Beanstalk**にデプロイする。**AWS RDS**を用いてデータベースを構築し、本番環境向けに適切に設定されていることを確認する。
