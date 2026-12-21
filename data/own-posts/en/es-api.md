---
title: ECMAScriptのAPIについて
genre: programming
---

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
