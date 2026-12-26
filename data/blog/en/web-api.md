---
title: Web API
genre: web
---

A Web API is an interface the browser exposes to JavaScript so a script can reach the page, the network, the device, and browser storage. The language core in `../ecmascript/` cannot touch any of these on its own. Web APIs are the bridge between the language and the platform, which is why they live in their own category rather than inside the language.

## Three API surfaces

A running script sees three distinct sets of APIs. The axis is where the API is defined and where it runs.

| Surface | Defined by | Runs in |
| --- | --- | --- |
| ECMAScript API | The ECMAScript specification | Anywhere a JavaScript engine runs |
| Web API | WHATWG / W3C | The browser only |
| Node.js API | Node.js | The server only |

Only the Web API surface is documented here. The ECMAScript API is covered under `../ecmascript/`, and the Node.js API under `../ecmascript/es-tools/node-js/`.

## Web API families

The Web API surface is large, so it is grouped by the concern each API serves. The families are mutually exclusive by concern and together cover the surface.

| Directory | Concern | Representative APIs |
| --- | --- | --- |
| `dom/` | Read and mutate the document | DOM, Shadow DOM, Mutation Observer |
| `network/` | Talk to a server | Fetch, XMLHttpRequest, WebSocket, Server-Sent Events, Beacon |
| `storage/` | Keep data on the client | Web Storage, IndexedDB, Cache, Cookie |
| `graphics-and-media/` | Draw and play media | Canvas, WebGL, Web Audio, WebRTC, Media Streams |
| `browser-control/` | Drive the browser and the environment | History, Geolocation, Notification, Clipboard, File, Fullscreen |
| `workers-and-performance/` | Run off the main thread and measure | Web Workers, Service Workers, Performance, Intersection Observer |
| `security/` | Cryptography and authentication | Web Crypto, Credential Management, WebAuthn |
| `device-and-sensors/` | Read hardware sensors | Gamepad, Device Orientation, Ambient Light |

## Residual

APIs that do not fit a family above, and APIs added after this note was written, belong under the family whose concern they match. When none fits, extend this table with a new family rather than filing the API loosely.

---

# Browser control

These APIs drive the browser itself and the surrounding environment rather than the document. The axis is the environment resource each one reaches.

| API | Resource |
| --- | --- |
| History | The session navigation stack and the URL |
| Geolocation| The device location|
| Notification | The desktop notification system |
| Clipboard | The system clipboard |
| File | The contents of a user-selected file |
| Drag and Drop | Drag interactions between elements and the desktop |
| Fullscreen | Fullscreen presentation of an element |
| Page Visibility | Whether the page is currently visible |

---

# Device and sensors

These APIs read hardware inputs and sensors. The axis is the input source.

| API | Source |
| --- | --- |
| Gamepad | A connected game controller |
| Device Orientation | The device orientation and motion sensors |
| Ambient Light Sensor | The ambient light sensor |

---

# Graphics and media

These APIs draw pixels and process audio and video. The axis is the kind of output each produces.

| API | Output |
| --- | --- |
| Canvas | Immediate-mode 2D drawing |
| WebGL | Hardware-accelerated 3D drawing |
| Web Audio | Audio synthesis and processing graphs |
| WebRTC | Real-time peer-to-peer audio and video |
| Media Streams | Access to the camera and microphone |
| Media Source Extensions | Adaptive streaming of media buffers |

---

# Security

These APIs perform cryptography and authentication in the browser. The axis is the security task each serves.

| API | Task |
| --- | --- |
| Web Crypto | Hashing, signing, and encryption primitives |
| Credential Management | Store and retrieve user credentials |
| Web Authentication (WebAuthn) | Passwordless authentication with hardware keys |

---

# Workers and performance

These APIs move work off the main thread and measure what the page does. The axis is whether the API runs code elsewhere or observes the running page.

| API | Purpose |
| --- | --- |
| Web Workers | Run script on a background thread |
| Service Workers | Intercept requests for offline caching and push |
| Performance | Read high-resolution timing of navigation and resources |
| Intersection Observer | Detect when an element enters the viewport |
| Mutation Observer | Watch the DOM tree for changes |
| Resize Observer | Watch an element for size changes |
