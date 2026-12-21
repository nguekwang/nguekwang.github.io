---
title: Keyboard-Driven Browsers
genre: linux
---

## qutebrowser Availability


### Gentoo


**Package:** `www-client/qutebrowser`


**Installation:**


```bash
emerge --ask www-client/qutebrowser
```


**Details:**

- Keyboard-driven, vim-like browser based on Python and Qt
- USE flags: adblock (enabled by default), widevine, pdf
- Python targets: python3_11, python3_12, python3_13
- Wiki: [https://wiki.gentoo.org/wiki/Qutebrowser](https://wiki.gentoo.org/wiki/Qutebrowser)

### Void Linux


**Package:** `qutebrowser`


**Installation:**


```bash
xbps-install -S qutebrowser
```


**Note:** Some users report issues with QtWebEngine after Mesa updates on Void. May need manual dependency management (python3-PyQt5-webengine, python3-PyQt5-webchannel).


## Modern Alternatives (Keyboard-Driven)


### Nyxt Browser (Most Modern)


**Description:** Lisp-based, Emacs-like with Vim bindings, highly programmable


**Features:**

- Fully keyboard-driven
- Uses QtWebEngine or GTK+/WebKit2
- Extensible with Common Lisp
- Very customizable and programmable

**Website:** [https://nyxt-browser.com/](https://nyxt-browser.com/)


### Vimb


**Description:** Lightweight WebKit-based browser with Vim keybindings


**Features:**

- Minimal, fast
- Pure keyboard navigation
- WebKit + GTK
- Simple configuration
- Lightweight footprint

### Jumanji


**Description:** Compact web browser with keyboard-focused interface


**Features:**

- Uses libwebkit and GTK+
- Inspired by vimperator
- Minimalist interface
- Keyboard-centric navigation

## Browser Extensions (Practical Alternative)


### Vimium (Firefox/Chrome)


**Features:**

- Vim-style navigation in mainstream browsers
- Less resource-intensive than full browsers
- Keep familiar browser while gaining keyboard control
- Simple to install and configure

### Surfingkeys (Firefox/Chrome)


**Features:**

- Advanced Vim-like controls
- Highly customizable
- Rich feature set for power users

### Other Extensions

- **Link Hints** - Hinting only
- **Vimmatic** - Vim-like shortcuts

## Recommendation

- **Keep qutebrowser** if it works for you - still actively maintained and robust
- **Try Nyxt** for a modern, highly programmable alternative with Lisp extensibility
- **Use Vimium** if you want Firefox/Chrome with keyboard navigation (most practical for daily use)
- **Try Vimb** for a lightweight, minimal alternative

## Additional Resources

- qutebrowser: [https://qutebrowser.org/](https://qutebrowser.org/)
- qutebrowser GitHub: [https://github.com/qutebrowser/qutebrowser](https://github.com/qutebrowser/qutebrowser)
- Nyxt Browser: [https://nyxt-browser.com/](https://nyxt-browser.com/)
- Vimium: Available on Firefox/Chrome extension stores
