---
title: Engines
genre: web
---

A browser runs a page with two engines working together: a rendering engine that turns HTML and CSS into pixels, and a JavaScript engine that executes the script. This directory covers both.

## Rendering engines

The rendering engine parses markup and styles, builds the render tree, lays it out, and paints it. The axis is the lineage each engine descends from.

| Engine | Used by | Note |
| --- | --- | --- |
| Blink | Chrome, Edge, Opera | Forked from WebKit in 2013 |
| WebKit | Safari | Descends from KHTML |
| Gecko | Firefox | Developed by Mozilla |
| Servo | Research, embedded | Parallel engine written in Rust |
| Goanna | Pale Moon | Fork of Gecko |
| EdgeHTML | Legacy Edge | Retired when Edge moved to Blink |
| Trident | Legacy Internet Explorer | Retired |

## JavaScript engines

The JavaScript engine parses, compiles, and runs the script, usually with a just-in-time compiler. Each rendering engine is paired with one.

| Engine | Used by | Developed by |
| --- | --- | --- |
| V8 | Chrome, Edge, Node.js | Google |
| JavaScriptCore | Safari | Apple |
| SpiderMonkey | Firefox | Mozilla |

V8 is open source, which is why it powers both Chrome and, through the same engine, server-side Node.js.
