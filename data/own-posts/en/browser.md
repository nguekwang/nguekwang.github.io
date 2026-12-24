---
title: Browser
genre: web
---

The browser is the runtime that turns web documents and web programs into an interactive page. It fetches resources over the network, parses markup and styles, runs scripts, and paints the result to the screen. This directory collects the knowledge of that platform, split by subsystem.

## Subsystem map

The classification axis is the layer of the platform each subsystem occupies, from the engine that runs everything up to the APIs a script calls.

| Directory | Layer | Contents |
| --- | --- | --- |
| `engines/` | Runtime | Rendering engines and JavaScript engines that execute a page |
| `html/` | Content | HTML elements and document structure |
| `css/` | Presentation | CSS syntax, the box model, layout, and styling |
| `ecmascript/` | Behavior | The JavaScript language: data types, operators, control flow, modules, and its tooling |
| `web-api/` | Platform API | Browser-exposed APIs a script calls, such as the DOM, networking, and storage |

## How the subsystems relate

A page is one document processed by four cooperating parts.

1. The engine parses HTML into a document tree and CSS into a style model, then runs the script.
2. `html/` defines the content and structure of that document.
3. `css/` defines how the document is presented.
4. `ecmascript/` defines the behavior, and reaches the document only through `web-api/`.

The language core in `ecmascript/` is portable and runs anywhere, including a server. The APIs in `web-api/` are the part that exists only inside a browser. Keeping the two apart is the reason `web-api/` is a sibling of `ecmascript/` rather than a child of it.

## Browser engines

Every browser pairs a rendering engine with a JavaScript engine. See `engines/` for detail.

| Browser | Rendering engine | JavaScript engine |
| --- | --- | --- |
| Chrome | Blink | V8 |
| Edge | Blink | V8 |
| Safari | WebKit | JavaScriptCore |
| Firefox | Gecko | SpiderMonkey |

## Developer tools

Every major browser ships a set of developer panels for inspecting a running page. They are a tool, not knowledge to file under a subsystem, so they are listed here for reference.

| Panel | Purpose |
| --- | --- |
| Elements / Inspector | Inspect and edit the live DOM and applied CSS |
| Console | Read log output and evaluate expressions |
| Sources | View source files, set breakpoints, step through script |
| Network | Inspect every request, its headers, timing, and payload |
| Performance | Profile rendering, scripting, and paint over a recorded trace |
| Memory | Take heap snapshots and find leaks |
| Application | Inspect storage, cookies, and service workers |
| Lighthouse | Audit performance, accessibility, SEO, and PWA readiness |

## Engines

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
