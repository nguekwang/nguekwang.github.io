---
title: Firefox Setup Preferences
genre: web
---

Personal reference for how Firefox should be configured when setting up a new profile/machine (independent of whatever automation script implements it).

## Privacy

- Telemetry disabled
- Tracking protection: Strict
- HTTPS-Only mode enabled
- Pocket disabled
- Firefox Studies disabled

## UI/UX

- Compact mode
- Bookmarks toolbar shown
- Animations disabled
- Don't close the window when the last tab closes
- Restore previous session on start

## Performance

- Hardware acceleration on
- WebRender enabled
- Content process count optimized

## Extensions (default set)

1. **uBlock Origin** — ad blocker
2. **Tree Style Tab** — vertical tabs
3. **Bitwarden** — password manager
4. **Dark Reader** — dark mode
5. **Vim Vixen** — Vim keybindings
6. **Multi-Account Containers** — container tabs
7. **Privacy Badger** — tracker blocking

## Containers

| ID | Name | Color | Icon | Purpose |
| --- | --- | --- | --- | --- |
| 1 | Personal | Blue | Fingerprint | Personal use |
| 2 | Work | Orange | Briefcase | Work |
| 3 | Banking | Green | Dollar | Banking/finance |
| 4 | Shopping | Pink | Cart | Shopping |
| 6 | Development | Purple | Fence | Dev work |
| 7 | Social Media | Turquoise | Chill | SNS |
| 8 | Gaming | Red | Gift | Gaming |
| 9 | Research | Yellow | Tree | Research |
| 10 | Temporary | Toolbar | Fruit | One-off/temporary |

## Wayland tweaks

If rendering issues appear under Wayland, try in `user.js`:

```javascript
user_pref("gfx.webrender.all", true);
user_pref("widget.wayland.use-vaapi", true);
```

## Tree Style Tab: hide the native tab bar

In `userChrome.css` (requires `toolkit.legacyUserProfileCustomizations.stylesheets = true` in `about:config`):

```css
#TabsToolbar {
  visibility: collapse !important;
}
```

## Passwords

Not managed via this preference set — use Bitwarden or another dedicated password manager rather than Firefox's built-in `logins.json`.

## References

- Firefox Enterprise Policy Templates: https://github.com/mozilla/policy-templates
- userChrome.css reference: https://www.userchrome.org/
- about:config reference: https://kb.mozillazine.org/About:config_entries
