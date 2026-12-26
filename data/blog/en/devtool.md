---
title: What is purpose of using Dev Tool?
genre: web
---

上手く行ってるかどうか。

[Chrome DevTools  |  Chrome for Developers](https://developer.chrome.com/docs/devtools)

## Panels

- **Recorder** — records user interactions with a web page and replays them later. Useful for debugging, performance testing, or automating repetitive tasks.
  - **Record Interactions**: start recording and perform actions on the page (clicking, scrolling, typing); these are recorded as a series of steps.
  - **Replay and Debug**: replay the recorded steps to check the page behaves as expected or identify bugs.
  - **Export Scripts**: export recordings as scripts (e.g. Puppeteer) to automate testing or integrate into CI/CD pipelines.
- **Sources** — inspect, debug, and modify the source files of a page (HTML, CSS, JavaScript).
  - **File System Access**: view and edit all files loaded by the page, including scripts, stylesheets, images, and other resources.
  - **Breakpoints**: pause execution at specific lines or conditions.
  - **Step Through Code**: step through code line-by-line.
  - **Call Stack and Scope**: inspect the call stack, variables, and their current values.
- **Network** — inspect and analyze network activity (HTTP/HTTPS requests).
  - **Request and Response Headers**: headers, status codes, response times, content.
  - **Performance Analysis**: measure resource loading time, identify bottlenecks.
  - **Filtering and Sorting**: filter by type (XHR, JS, CSS, images, etc.) or sort to find critical resources.
  - **Throttling**: simulate slower network speeds.
- **Performance** — analyze runtime performance (CPU/memory usage).
  - **Record Performance**: capture a trace while interacting with the page (frame rate, scripting, rendering, painting).
  - **Analyze Timeline**: examine the recorded timeline for slow tasks, rendering issues, bottlenecks.
  - **JavaScript Profiling**: view function call stacks and their performance impact.
- **Memory** — diagnose memory usage issues.
  - **Heap Snapshot**: capture snapshots of the JS heap to inspect retained objects.
  - **AllocationTimeline**: record allocations over time to find objects consuming significant memory.
  - **Memory Leak Detection**: detect objects that should be freed but are still retained.
- **Application** — storage-related features: cookies, local storage, session storage, IndexedDB, service workers.
  - **Inspect Storage**: view, modify, or delete cookies/local storage/session storage/IndexedDB.
  - **Service Workers**: inspect and manage service workers (offline caching, background tasks).
  - **Cache Management**: view/clear cache storage, including service-worker-managed assets.
  - **Manifest and PWA Audits**: check the manifest file and PWA readiness.
- **Security** — SSL/TLS certificate details and mixed-content warnings.
  - **SSL/TLS Information**: issuer, expiration date, protocol versions.
  - **Mixed Content Warnings**: secure pages loading insecure content.
  - **Subresource Integrity (SRI)**: verify third-party resources haven't been tampered with.
- **Lighthouse** — open-source automated tool auditing performance, accessibility, best practices, SEO, and PWA capabilities.
  - **PWA capabilities**: features letting a web app provide a native-app-like experience — smooth performance, offline functionality, home-screen presence, full-screen interface, access to device features, consistent UI across platforms.
  - **Installability**: whether the app can be added to the device home screen. Requires a Web App Manifest (JSON describing name, icons, start URL, display properties), a service worker (offline/background processing), and a secure (HTTPS) context.
  - **Performance / Accessibility / SEO / Best Practices Audits**: loading speed, interactivity, rendering performance, accessibility issues, metadata/mobile-friendliness, HTTPS usage, request-size minimization, secure connections.

## Misc notes

- **Polyfill**: code that implements a feature on browsers that don't support it natively. See [MDN: Polyfill](https://developer.mozilla.org/ja/docs/Glossary/Polyfill).
- The HTML form `action` attribute has no security function on its own — it just specifies where to submit the form data. Never leave `action=""` blank/malformed, and never submit sensitive form data without additional protections; unvalidated forms are also a common vector for XSS and similar attacks.
