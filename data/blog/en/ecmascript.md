---
title: ECMAScript
genre: programming
---

ECMAScript is the standardized core of the JavaScript language. It defines the syntax, the type system, and the built-in objects, independent of any host. A browser adds the Web APIs in `../web-api/`; a server adds the Node.js APIs in `es-tools/node-js/`. This directory covers the language itself.

## Topics

The axis is the part of the language each subdirectory describes, ordered from the values a program holds to the tools that run it.

| Path | Topic |
| --- | --- |
| `data/` | How values and collections are declared and evaluated |
| `data-type/` | The type system: primitive types and objects |
| `operator/` | Operators, their precedence, and associativity |
| `structure/` | Control flow: sequence, branching, iteration, exceptions |
| `json/` | JSON notation |
| `sync-async/` | Synchronous and asynchronous execution on the main thread |
| `es-tools/` | The runtime and tooling around the language: Node.js, Bun, Vanilla.js |
| `external/` | External references: language history, documentation, web frameworks |
| `verb/` | Operator reference material |

## Syntax notes

Single-file notes on language syntax sit at this level.

| File | Topic |
| --- | --- |
| `stx-identifier.md` | Identifiers and naming |
| `stx-data-type.md`, `stx-n-datatype.md` | Type syntax |
| `stx-operator.md` | Operator syntax |
| `stx-method.md` | Method syntax |
| `stx-scope.md` | Scope: global, script, function, block, module |
| `orthographic-rules.md` | Orthographic rules |
| `pkg-module.md`, `pkg-importion.md` | Modules, import, and export |
| `es-api.md` | The three API surfaces: ECMAScript, Web, and Node.js |
| `typescript.md` | TypeScript, the typed superset |

## Note

`reorganize-docs-issue.md` is a standing proposal to refactor this subtree further. It predates the current layout and is kept as a record.

## ECMAScriptのAPIについて

## 3種類ある
- ECMAScript APIはどこでも動く。
- Web APIはブラウザで動く。
- Node.js APIはサーバで動く。

## ECMAScript API
Array API - Working with arrays (map, filter, reduce, etc.)
Object API - Object manipulation and inspection
Promise API - Handling asynchronous operations
String API - String manipulation methods
Date API - Date and time operations
Math API - Mathematical operations
RegExp API - Regular expression pattern matching
JSON API - Parsing and stringifying JSON data
Proxy API - Intercepting and customizing object operations
Reflect API - Metaprogramming operations
Symbol API - Creating unique identifiers
Map/Set/WeakMap/WeakSet APIs - Advanced data structures

## Web API
### Document & DOM Manipulation:
DOM API - Manipulating HTML elements
HTML5 APIs - Various HTML-related features
Shadow DOM API - Encapsulated DOM trees

### Network & Communication:
Fetch API - Making HTTP requests
WebSocket API - Real-time bidirectional communication
XMLHttpRequest API - Legacy HTTP requests
Beacon API - Sending data to server (analytics)
Server-Sent Events API - Server push notifications

### Storage:
Web Storage API (localStorage/sessionStorage) - Client-side data storage
IndexedDB API - Client-side database
Cache API - Caching resources for offline use
Cookie API - Managing HTTP cookies

### Graphics & Media:
Canvas API - 2D drawing
WebGL API - 3D graphics
Web Audio API - Audio processing and synthesis
WebRTC API - Real-time audio/video communication
Media Stream API - Accessing camera/microphone
Media Source Extensions API - Advanced media streaming

### Browser Features:
History API - Browser navigation history
GeolocationAPI - Getting user location
Notification API - Desktop notifications
Clipboard API - Accessing clipboard
File API - Reading file contents
Drag and Drop API - Drag-and-drop interactions
Fullscreen API - Fullscreen mode control
Page Visibility API - Detecting when page is visible
Battery Status API - Battery information
Vibration API - Device vibration

### Performance & Workers:
Web Workers API - Background threads
Service Worker API - Offline functionality and caching
Performance API - Performance monitoring
Intersection Observer API - Detecting element visibility
Mutation Observer API - Watching DOM changes
Resize Observer API - Monitoring element size changes

### Security & Authentication:
Web Crypto API - Cryptographic operations
Credential Management API - Managing credentials
Web Authentication API (WebAuthn) - Passwordless authentication

### Device & Sensors:
Gamepad API - Game controller input
Device Orientation API - Device orientation sensors
Ambient Light Sensor API - Light sensor data

## Node.js API
- File System API (fs) - File operations
- HTTP/HTTPS API - Creating servers and making requests
- Path API - File path manipulation
- Process API - Process information and control
- Buffer API - Binary data handling
- Stream API - Streaming data processing
- Events API - Event emitters
- Child Process API - Spawning processes
- Crypto API - Cryptographic functions
- OS API - Operating system utilities

## history

- Netscape Navigator (JavaScript)
- Internet Explorer (JScript)
は非互換だったため、仕様を統一するためにECMAScriptが誕生した。

- ECMAScriptは言語仕様のこと。
    
    ECMAScriptに則って作られた言語がJavaScript。
    
    - JavaScript Version Table
        
        
        | Release Year | Version | Common Name |
        | --- | --- | --- |
        | 2009 | Edition 5 | ES5 |
        | 2011 | Edition 5.1 | ES5 |
        | 2015 | Edition 6 | ES2015 (ES6) |
        | 2016 | Edition 7 | ES2016 (ES7) |
        | 2017 | Edition 8 | ES2017 (ES8) |
        | 2018 | Edition 9 | ES2018 (ES9) |
        | 2019 | Edition 10 | ES2019 (ES10) |
        | 2020 | Edition 11 | ES2020 (ES11) |
        | 2021 | Edition 12 | ES2021 (ES12) |
        | 2022| Edition 13 | ES2022(ES13) |
    - ECMAScript Specification Decision Process
        
        
        | Stage | Common Name | Summary |
        | --- | --- | --- |
        | Stage 0 | Strawman | Idea Level |
        | Stage 1 | Proposal | Feature Suggestion/Review |
        | Stage 2 | Draft | Tentative Specification |
        | Stage 3 | Candidate | Testing/Implementation |
        | Stage 4 | Finished | Specification Finalized |

## External references

Material sourced from outside this knowledge base: the language's history, its official documentation, and the web frameworks built on it.

| Path | Topic |
| --- | --- |
| `history.md` | History of JavaScript |
| `documentation.md` | MDN JavaScript site structure, the JavaScript landing page, tutorials |
| `mdn-js-reference.md` | MDN reference excerpts: Expressions and operators, Standard built-in objects |
| `doc-mozilla.md` | What JavaScript is, how it runs, the term JavaScript and ECMAScript, with notes |
| `doc-mozilla-learning-path.md` | MDN's recommended learning path, reference, and the JavaScript technologies overview (DOM APIs, implementations, shells, tools) |
| `dev-web/` | Web frameworks built on JavaScript |
