---
title: Cookie
genre: web
---

This page documents the history of stateful HTTP and the evolution of Cookies — from their original invention as a session management mechanism to their current role at the center of web privacy regulation.


---


# The Stateless Nature of HTTP


HTTP (HyperText Transfer Protocol) was designed by Tim Berners-Lee in 1989–1991 as a simple, stateless request-response protocol. Each HTTP request is entirely independent — the server retains no memory of previous interactions with the same client.


This design was intentional: statelessness makes the protocol simple, scalable, and fault-tolerant. However, as the web evolved from a document-sharing system into an interactive application platform, statelessness became a significant engineering obstacle.


**The core problem:**

> A user logs in -> navigates to the next page -> the server has no memory of the login.

---


# The Invention of Cookies (1994)


## Origin


Cookies were invented by **Lou Montulli**, an engineer at **Netscape Communications**, in **1994**. The immediate motivation was a concrete engineering requirement: implementing a **shopping cart** for **MCI**, a Netscape client.


The challenge was straightforward — how could a server remember which items a user had added to a cart across multiple stateless HTTP requests?


Montulli's solution was the Cookie: a small piece of data sent by the server to the browser, stored locally, and returned automatically on subsequent requests to the same domain.


## The Name


The term "Cookie" was borrowed from the computing concept of a **"magic cookie"** — a token passed between programs to maintain context. The name was informal and stuck.


---


# Timeline: Stateful HTTP and Cookie Evolution


## 1994 — Cookie Invented

- Lou Montulli creates Cookies at Netscape.
- Original use case: shopping cart state management.
- Netscape Navigator implements Cookie support.

## 1995 — Rapid Browser Adoption

- Internet Explorer adopts Cookie support.
- Cookies become a de facto standard across browsers.
- Primary use cases: session management, login persistence, user preferences.

## 1997 — First Formal Standard: RFC 2109

- IETF publishes RFC 2109, the first formal Cookie specification.
- Introduces the `Domain`, `Path`, `Expires`, and `Secure` attributes.
- Attempts to restrict Third-Party Cookies — largely ignored by browsers at the time.

## Late 1990s–2000s — Marketing Discovers Cookies

- Advertising networks begin exploiting **Third-Party Cookies** to track users across multiple websites.
- Cross-site behavioral profiles are built and sold to advertisers.
- This was not an original intended use case — it was an emergent commercial repurposing of the mechanism.

## 2000 — P3P (Platform for Privacy Preferences)

- W3C introduces P3P as a framework for communicating privacy policies machine-readably.
- Intended to give users control over Cookie-based tracking.
- Largely ineffective and eventually abandoned.

## 2011 — RFC 6265: The Current Standard

- IETF publishes RFC 6265, superseding RFC 2109.
- Clarifies Cookie behavior, introduces more rigorous parsing rules.
- Adds groundwork for the `HttpOnly` attribute to mitigate XSS attacks.

## 2016 — GDPR Preparation Begins (EU)

- The EU's General Data Protection Regulation (GDPR) is adopted.
- Enforced from **May 2018**.
- Requires explicit user consent for non-essential Cookies.
- Triggers the widespread adoption of Cookie consent banners.

## 2017 — Safari ITP 1.0

- Apple introduces **Intelligent Tracking Prevention (ITP)** in Safari.
- Restricts Third-Party Cookies based on cross-site tracking detection.
- Marks the beginning of browser-level Cookie regulation.

## 2019 — SameSite Attribute Enforced (RFC 6265bis)

- Google Chrome begins enforcing `SameSite=Lax` as the default Cookie policy.
- Cookies intended for cross-site use must explicitly declare `SameSite=None; Secure`.
- Significantly impacts Third-Party Cookie-based tracking.

## 2020 — Safari Blocks All Third-Party Cookies

- Safari (ITP 2.3+) blocks **all Third-Party Cookies** by default.
- Firefox follows with Enhanced Tracking Protection (ETP).

## 2024 — Chrome Third-Party Cookie Phase-out Begins (then paused)

- Google begins testing Third-Party Cookie deprecation in Chrome (1% of users, Q1 2024).
- Due to regulatory and industry pushback, full deprecation is **postponed indefinitely**.
- Google proposes the **Privacy Sandbox** as an alternative (Topics API, CHIPS, etc.).

## Present — The Post-Third-Party-Cookie Era

- First-Party Cookies remain standard and supported.
- Server-Side Tracking emerges as the primary strategy for resilient, privacy-compliant data collection.
- The industry is actively transitioning toward cookieless identity solutions.

---


# Summary: From Session Tool to Privacy Battleground


| Era          | Primary Cookie Use           | Key Development                                   |
| ------------ | ---------------------------- | ------------------------------------------------- |
| 1994         | Shopping cart, session state | Cookie invented by Lou Montulli                   |
| 1995–2000    | Login, preferences           | Browser-wide adoption                             |
| 2000s        | Cross-site ad tracking       | Third-Party Cookie abuse begins                   |
| 2011         | Standardization              | RFC 6265 published                                |
| 2016–2020    | Privacy regulation           | GDPR, ITP, SameSite enforcement                   |
| 2022–present | Compliance & alternatives    | Japan law, Chrome phase-out, Server-Side Tracking |


---


# Key Takeaway

> Cookies were invented to solve a fundamental engineering problem — statelessness in HTTP. Their privacy implications were entirely a consequence of commercial repurposing, not original design intent. The ongoing regulatory response is best understood as an attempt to restore Cookies to something closer to their original, scoped purpose.
