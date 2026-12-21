---
title: DOM
genre: web
---

The Document Object Model is the object representation of a parsed HTML document held in memory. HTML is markup and cannot be manipulated on its own; the browser parses it into a tree of nodes, and a script edits that tree through the DOM. A change to the tree is reflected on the page.

## Interfaces

The axis is the role each interface plays in the tree.

| Interface group | Role |
| --- | --- |
| `Node`, `Document`, `Element` | The core tree: every node, the root document, and an element node |
| `CharacterData`, `Text`, `Comment` | Leaf content nodes |
| `Event`, `EventTarget`, `CustomEvent` | Dispatch and listen for events |
| `MutationObserver`, `AbortController`, `AbortSignal` | Observe changes and cancel work |
| `DOMParser`, `Range`, `NodeIterator`, `TreeWalker` | Parse and traverse |

## Files

- `overview.md` lists the DOM interfaces with links to their reference.
- `manipulation.md` covers reading, creating, and removing nodes.

---

[`AbortController`](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)

[`AbortSignal`](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal)

[`AbstractRange`](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange)

[`Attr`](https://developer.mozilla.org/en-US/docs/Web/API/Attr)

[`CDATASection`](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection)

[`CharacterData`](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData)

[`Comment`](https://developer.mozilla.org/en-US/docs/Web/API/Comment)

[`CustomEvent`](https://developer.mozilla.org/en-US/docs/Web/API/CustomEvent)

### DOM-

[`DOMError`](https://developer.mozilla.org/en-US/docs/Web/API/DOMError)

[`DOMException`](https://developer.mozilla.org/en-US/docs/Web/API/DOMException)

[`DOMImplementation`](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation)

[`DOMParser`](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser)

[`DOMPoint`](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint)

[`DOMPointReadOnly`](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly)

[`DOMRect`](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect)

[`DOMTokenList`](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList)

### Document

`Document` 

`DocumentFragment`

[`DocumentType`](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType)

[`Element`](https://developer.mozilla.org/en-US/docs/Web/API/Element) 

### Event-

[`Event`](https://developer.mozilla.org/en-US/docs/Web/API/Event)

[`EventTarget`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)

[`HTMLCollection`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection)

### Mutation-

[`MutationObserver`](https://developer.mozilla.org/en-US/docs/Web/API/MutationObserver)

[`MutationRecord`](https://developer.mozilla.org/en-US/docs/Web/API/MutationRecord)

### Node

[`NamedNodeMap`](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap)

[`Node`](https://developer.mozilla.org/en-US/docs/Web/API/Node)

[`NodeIterator`](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator)

[`NodeList`](https://developer.mozilla.org/en-US/docs/Web/API/NodeList)

[`ProcessingInstruction`](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction)

[`Range`](https://developer.mozilla.org/en-US/docs/Web/API/Range)

[`StaticRange`](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange)

[`Text`](https://developer.mozilla.org/en-US/docs/Web/API/Text)

[`TextDecoder`](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder)

[`TextEncoder`](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder)

[`TimeRanges`](https://developer.mozilla.org/en-US/docs/Web/API/TimeRanges)

[`TreeWalker`](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker)

[`XMLDocument`](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument)

---

## 

```html
<ul id="tree">
    <li class="folder">インド・ヨーロッパ語族
    <ul class="children">
        <li class="folder">ゲルマン語派
        <ul class="children">
            <li><a href="/languages/german.html">ドイツ語</a></li>
            <li><a href="/languages/english.html">英語</a></li>
        </ul>
        </li>
        <li class="folder">ロマンス語派
        <ul class="children">
            <li><a href="/languages/french.html">フランス語</a></li>
        </ul>
        </li>
    </ul>
    </li>
    <li class="folder">ウラル語族
    <ul class="children">
        <li><a href="/languages/finnish.html">フィンランド語</a></li>
    </ul>
    </li>
</ul>
<style>
    ul { list-style: none; padding-left: 1em; }
    .folder::before { content: '▶'; margin-right: 5px; cursor: pointer; }
    .folder.open::before { content: '▼'; }
    .children { display: none; margin-left: 1em; }
    .folder.open > .children { display: block; }
</style>
<script>
    document.querySelectorAll('.folder').forEach(folder => {
    folder.addEventListener('click', e => {
        if (e.target === folder) {
        folder.classList.toggle('open');
        }
    });
    });
</script>
```
