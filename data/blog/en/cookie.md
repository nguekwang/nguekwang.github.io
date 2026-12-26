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

## Storage

The client-side storage APIs keep data in the browser between requests and across sessions. The axis is capacity and lifetime.

| API | Capacity | Lifetime |
| --- | --- | --- |
| Session Storage | Around 5 MB | Until the tab closes |
| Local Storage | Around 5 MB | Until explicitly cleared |
| IndexedDB | Large, quota-based | Until explicitly cleared |
| Cache | Large, quota-based | Managed by the app, for offline assets |
| Cookie | About 4 KB | Per an expiry, and sent with every request |

The rest of this page covers Session Storage and Local Storage, the two Web Storage APIs.

In actual web development, **Session Storage** and **Local Storage** are used to store data on the client side (i.e., in the user's web browser) using the Web Storage API. Both storage types provide a way to save key-value pairs in a web application, but they have different purposes, lifecycles, and use cases. Here's how each is typically used:
### 1 Session Storage
**Session Storage** is used to store data for the duration of a single session, which is the period the web page is open in the browser. The data is cleared once the page or tab is closed. Here are common uses for session storage:
#### Common Use Cases for Session Storage:
- **Temporary Data Storage**: Store temporary data that only needs to persist while the user is on the page or navigating between pages in the same session. For example, if a user fills out a multi-step form, session storage can save their input between steps.  - **Maintaining State Across Page Reloads**: Help maintain state across page reloads during a session. For example, storing the state of a toggle or dropdown menu so that it remains in the same state if the user reloads the page.
- **Handling Browser Back/Forward Navigation**: Keep track of the user's navigation or filter settings, so when they use the browser's back and forward buttons, the application can restore the previous state accordingly.
- **Session-Specific User Data**: Store user-specific data that is sensitive or needs to be temporary. For instance, keeping a session token for authentication or session ID that expires when the browser tab is closed.
#### Key Characteristics of Session Storage:
- **Lifecycle**: Data is available for the duration of the page session, including page reloads and restores, but it is cleared when the tab or browser is closed.- **Scope**: Data is scoped to the page tab and is not shared across different tabs or windows, even if they belong to the same domain.- **Size Limit**: Generally, session storage is limited to around 5-10 MB, depending on the browser.
### 2 Local Storage
**Local Storage** is used to store data persistently in the browser, even after the browser is closed and reopened. It is intended for storing less sensitive data that needs to be available across sessions.
#### Common Use Cases for Local Storage:
- **Storing User Preferences**: Save user preferences that persist across sessions, such as theme settings (dark or light mode), language preferences, or user-specific settings for a web application.
- **Caching Static Data**: Cache data that doesn't frequently change or is used often, such as product categories or dropdown values. This can improve performance by reducing server requests for the same data.
- **Remembering User State**: Remember user actions or state across multiple visits. For example, if a user has added items to a shopping cart but hasn’t completed the purchase, local storage can save the cart state so that it persists even after the user closes and reopens the browser.
- **Storing Tokens for Authentication**: Store authentication tokens, such as JSON Web Tokens (JWTs), for user sessions. However, this should be done cautiously due to security considerations (e.g., XSS vulnerabilities).
- **Progress Tracking**: Save the user's progress in a course, quiz, game, or tutorial, so they can pick up where they left off even after closing the browser.
#### Key Characteristics of Local Storage:
- **Lifecycle**: Data persists indefinitely in the browser until explicitly cleared by the user or through the application's code.- **Scope**: Data is scoped to a specific domain and can be accessed by all pages within that domain.- **Size Limit**: Similar to session storage, local storage is typically limited to around 5-10 MB per domain, depending on the browser.
### Key Differences Between Session Storage and Local Storage:
| Feature                  | Session Storage                                   | Local Storage                                         ||--------------------------|--------------------------------------------------|-------------------------------------------------------|| **Persistence**          | Temporary (only for the session)                  | Persistent (until cleared)                            || **Data Sharing**         | Not shared across tabs or windows                 | Shared across tabs and windows                        || **Scope**                | Per tab or window                                 | Per domain (accessible by any page on the same domain) || **Use Cases**            | Temporary data, single-session data, session state| User preferences, caching, cross-session data          || **Size Limit**           | 5-10 MB (browser-dependent)                      | 5-10 MB (browser-dependent)                           || **Clearance**            | Cleared on tab/window close                       | Cleared explicitly or by browser settings             |
### Security Considerations:
- **Local Storage** should not be used to store sensitive data like passwords or personal information, as it is accessible via JavaScript and vulnerable to cross-site scripting (XSS) attacks.- **Session Storage** can be used for more sensitive data in a short-lived session, but it should still be used cautiously to prevent security vulnerabilities.
### Conclusion
In web development, **Session Storage** is best suited for storing short-term, temporary data that only needs to persist during a single session. In contrast, **Local Storage** is ideal for persisting user data, preferences, and other information that should be retained across multiple sessions. Both storage types should be used with consideration for security, size limitations, and data sensitivity.
