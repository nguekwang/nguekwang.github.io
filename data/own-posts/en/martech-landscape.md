---
title: B2B MarTech Landscape
genre: society
---

## Executive Summary

B2B marketing technology for customer communication resolves into three stacked layers, plus one cross-cutting constraint:

1. **Data layer** — collects and organizes audience/customer data (DMP -> CDP -> Composable CDP)
2. **Decisioning layer** — turns that data into a communication scenario (One-to-One marketing, CCCM)
3. **Activation layer** — delivers the message through a channel (online advertising, email, push)
4. **Cross-cutting constraint** — privacy regulation, which has shaped what each layer above is allowed to collect and do since the late 19th century

Every layer serves one objective function: **Relevancy** — making the message feel like it is meaningfully about the recipient, at the moment they receive it. A technically sophisticated stack that fails to produce relevancy is, from the customer's perspective, just noise.

---

## 1 The Objective Function: Relevancy

### Definition

**Relevancy** (adj. _relevant_) literally translates to "relatedness," but in a marketing context it carries a richer meaning:

- "Meaningful to that person"
- "Matches their interest or preference"
- "Feels like it's about me" — i.e., perceived as _jibungoto_ (自分ごと)

There is no perfect Japanese equivalent, so the term is used as-is in Japanese marketing contexts: **レリバンシー**.

### Why Relevancy Matters

No matter how well-crafted a marketing message is, if it is not relevant to the customer at that moment, it is nothing more than noise — effectively spam.

> Relevancy is the prerequisite for any marketing effect. Without it, open rates, CVR, and engagement cannot be expected.

The intersection of **what the company wants to communicate (A)** and **what the customer finds relevant (B)** — i.e., **A ∩ B** — is what all marketing technology, including ad tech, is designed to identify and maximize. Every layer described in this document (data, decisioning, activation) is, ultimately, a different lever for enlarging A ∩ B.

### Relevancy by Communication Type

| Communication Type | Relevancy Level | Reason |
| --- | --- | --- |
| Mass communication (email magazine) | Low | Sent to everyone regardless of context |
| Company-initiated One-to-One | Medium | Segmented by historical data, but still company-driven |
| Customer-initiated One-to-One | High | Triggered by the customer's own action — the "why" is clear |

Customer-initiated One-to-One achieves the highest relevancy because the customer already knows why they received the message. That clarity removes the sense of intrusion and makes the communication feel personal and helpful.

### Practical Implication

Relevancy is not only about **content matching** — it is equally about **timing**. The same message delivered at the wrong moment loses its relevancy entirely. This is the foundation of the **"Timing One-to-One"** concept, covered in §3.

**Example — Cart abandonment email:**

- A purchase-push email ("5% off!") -> low relevancy for a hesitating customer
- A service-oriented email ("Any questions? We'll hold your item.") -> high relevancy, addresses actual concerns

The latter wins on CVR precisely because it matches what the customer actually needs at that moment.

---

## 2 Data Layer: DMP -> CDP -> Composable CDP

The data layer is where audience and customer data is collected, unified, and made activatable. It has evolved through three stages, driven mainly by two forces: the cookieless transition (forcing a shift from third-party to first-party, identity-resolved data) and the maturity of cloud data warehouses (making an all-in-one vendor unnecessary).

### 2.1 DMP — Data Management Platform

#### What Is a DMP?

A **Data Management Platform (DMP)** is a centralized system that collects, organizes, and activates audience data from multiple sources — enabling data-driven digital marketing at scale. A DMP integrates first-party (owned), second-party (partner), and third-party (purchased) data into a unified audience profile layer. It sits at the heart of traditional data-driven marketing stacks, enabling targeting, personalization, and measurement — traditionally on **pseudonymous, cookie-based** data rather than resolved, identity-linked profiles.

#### Core Functions

- **Data ingestion** — collecting behavioral, transactional, and demographic signals from web, app, CRM, and ad ecosystems
- **Audience segmentation** — building and managing granular audience segments
- **Activation** — pushing segments to DSPs, SSPs, email platforms, and other execution channels
- **Analytics** — measuring reach, overlap, and conversion across segments

#### Player Landscape

| Category | Representative Players |
| --- | --- |
| Pure-play DMP | Lotame, Adobe Audience Manager, Oracle BlueKai |
| Cloud / CRM integrated | Salesforce DMP (formerly Krux), Google DV360, Amazon DSP |
| Ad-tech integrated | The Trade Desk, Xandr (Microsoft), LiveRamp |
| CDP / DMP convergence | Segment (Twilio), mParticle, Tealium |

DMP value differs by role in the advertising ecosystem:

- **Advertisers** — use DMP to build private audiences from CRM + site data, reducing reliance on third-party segments
- **Media / Publishers** — monetize first-party audience data by packaging and exposing it to demand-side buyers
- **Agencies / Ad platforms** — use DMP for cross-client data strategy, lookalike modeling, and attribution

#### Advertiser Data Activation Steps

1. **Data inventory** — audit all available first-party signals (CRM, web analytics, purchase history)
2. **Tag deployment** — implement DMP tags across owned properties to capture behavioral data
3. **Segment design** — define audience taxonomies aligned with campaign goals
4. **DSP integration** — connect DMP to DSP for programmatic activation
5. **Measurement loop** — feed conversion data back into DMP to refine segments

#### Private DMP vs. Private DSP

| Dimension | Private DMP | Private DSP |
| --- | --- | --- |
| Primary role | Data management & segmentation | Media buying & bid execution |
| Data ownership | Advertiser | Advertiser / Agency |
| Key output | Audience segments | Impression-level decisions |
| Typical stack position | Upstream | Downstream |

The two are complementary: Private DMP produces the intelligence; Private DSP executes on it.

#### Enterprise Challenges

Despite abundant data, most organizations face three structural problems:

- **Volume without utility** — data is collected but not cleaned, labeled, or accessible
- **Silo fragmentation** — marketing, sales, and product data reside in separate systems
- **Latency** — batch processing delays undermine real-time activation

Effective DMP operation requires a continuous cycle: **Collect -> Unify -> Analyze -> Activate -> Measure -> Refine**. Organizations that break this cycle at any step fail to realize DMP value. This also requires the right talent: data engineers (pipelines), marketing analysts (segment strategy, A/B testing), and MarTech architects (platform integration, governance) — DMP adoption often serves as a catalyst for broader data-culture transformation.

### 2.2 CDP — Customer Data Platform

A **Customer Data Platform (CDP)** is the identity-resolved counterpart to a DMP: instead of pseudonymous, cookie-based profiles, it unifies data under a **persistent, identity-linked customer record** (a single customer ID spanning web, app, POS, CRM, and support touchpoints). Where a DMP is built for anonymous audience targeting (mainly ad activation), a CDP is built for known-customer personalization (email, app, on-site, CS).

As third-party cookies are deprecated, the DMP/CDP boundary has largely collapsed: most vendors now sell a converged platform combining real-time identity resolution with audience activation.

### 2.3 Composable CDP

A **packaged CDP** ships as a single, vendor-owned product: it copies customer data out of the company's systems into the vendor's own proprietary store, and bundles data storage, identity resolution, segmentation, and activation into one box.

A **Composable CDP** rejects that bundling. Instead of copying data into a vendor silo, it keeps the existing data warehouse (Snowflake, BigQuery, Databricks, …) as the single source of truth, and assembles CDP *functionality* — identity resolution, segmentation, activation — as modular tools that read and write directly against that warehouse, typically via reverse ETL.

#### Packaged CDP vs. Composable CDP

| | Packaged CDP | Composable CDP |
| --- | --- | --- |
| Data location| Copied into the vendor's proprietary store | Stays in the existing data warehouse (Snowflake, BigQuery, Databricks, …) |
| Architecture | Single all-in-one product | Best-of-breed tools composed on top of the warehouse |
| Data movement | Export/import to and from the vendor | Direct read/write via reverse ETL |
| Flexibility | Bound to the vendor's feature set | Individual components can be swapped or extended |
| Governance | Split across source systems and vendor store | Centralized in the warehouse the company already governs |

#### Typical Components

- **Data warehouse** — Snowflake, BigQuery, Databricks, etc. (the single source of truth)
- **Identity resolution / segmentation** — dbt or SQL-based modeling, or a dedicated audience-building tool
- **Activation (reverse ETL)** — tools such as Hightouch or Census that sync warehouse segments out to ad platforms, MA tools, and CRM
- **Event collection (optional)** — Segment, RudderStack, etc., when a dedicated event pipeline is still needed

#### Benefits and Trade-offs

- **Benefits** — no vendor lock-in for the data itself; governance stays in the warehouse the company already controls; reuses existing data-engineering and dbt investment; only the needed modules are adopted, containing both cost and complexity
- **Trade-offs** — requires in-house data engineering capability to build and operate (more setup effort than an all-in-one package); multiple vendors must be integrated and kept in sync

### 2.4 Data Layer Summary

| | DMP | CDP | Composable CDP |
| --- | --- | --- | --- |
| Identity | Pseudonymous (cookie-based) | Resolved (known customer) | Resolved (known customer) |
| Primary use | Anonymous audience targeting for ads | Known-customer personalization | Known-customer personalization |
| Data ownership | Vendor-hosted | Vendor-hosted | Company's own warehouse |
| Composition | Bundled product | Bundled product | Modular, best-of-breed |

---

## 3 Decisioning Layer: One-to-One & CCCM

The decisioning layer turns unified customer data into a communication scenario — deciding *who* gets *what message*, and *when*.

### 3.1 One-to-One Marketing — Origins

The concept of One-to-One Marketing was introduced in _The One to One Future_ (Don Peppers & Martha Rogers, 1993).

- **One-to-One Marketing**: understanding each customer's needs and preferences, delivering tailored products/services to maximize customer satisfaction and LTV (Life Time Value)
- **One-to-One Communication**: the communication methodology based on the above philosophy
- **Relationship Marketing** (its foundation): building strong customer relationships to maximize long-term revenue — not just one-time purchases

> The essence of One-to-One is not just about matching content to individuals. It is about making the customer _feel_ — "they remembered me," "they chose this for me," "I was treated specially."

One-to-One Marketing prioritizes **customer share** over market share:

| Concept | Approach | Focus |
| --- | --- | --- |
| Market Share 5% | Acquire 1 in 20 customers across the entire market | Mass advertising, new customer acquisition |
| Customer Share-based Market Share 5% | Acquire 5% of customers with 100% loyalty | Deepening relationships with existing customers |

The latter is more realistic and enables stable, efficient business — this is the One-to-One mindset.

#### The Evolution (and Distortion) of One-to-One

In the ~20 years since _ONE to ONE Marketing_ was published, customer data expanded dramatically, analytics/optimization technology became cheap, and the internet and mobile devices reduced the cost of One-to-One execution. As a result, One-to-One communication drifted from **LTV maximization** toward **short-term ROI maximization** (CPA, CVR).

> Risk: Pursuing only CPA/CVR metrics — no matter how precise the matching — can lead to coercive, _Minority Report_-like One-to-One communication, which is far from the original concept and destroys customer relationships.

With internet and social-media maturity, the center of marketing shifted from companies to consumers, and corporate marketing messages are trusted less than reviews and reputation. This is why **Customer Centric** thinking re-emerged, and why CCCM (Cross-Channel Communication Management) is now positioned as the practical framework to realize the original One-to-One concept in today's cross-channel environment.

```
Original One-to-One (LTV-focused)
  → Distorted into short-term ROI tools
    → Market maturity demands return to LTV-focused relationships
      → CCCM as the modern implementation
```

### 3.2 Two Types of One-to-One

One-to-One communication splits into two fundamentally different types, based on **who initiates** the communication.

| | Company-initiated One-to-One | Customer-initiated One-to-One |
| --- | --- | --- |
| **Trigger** | Company's intent / promotion plan | Customer's action or situation change |
| **Data used** | Historical data (past behavior) | Real-time behavioral data |
| **Design approach** | Segmentation -> Targeting -> Content optimization | Customer journey-based scenario |
| **Relevancy** | Medium | High (perceived as "just for me") |
| **Operational cost** | High | Relatively lower once automated |
| **Typical examples** | RFM-based loyalty programs, cluster-targeted DMs | Cart abandonment emails, transactional mails, location-based push |

**Company-initiated**: the company starts with a message it wants to deliver, then segments, targets, and optimizes using accumulated historical data (e.g., RFM analysis). Limitation: high content/operational cost, and — even when well-segmented — it is often still perceived as a promotional push.

**Customer-initiated**: communication is triggered by the customer's own action or situational change (a purchase, a browse, a location change), detected in real time, and answered automatically. Because the reason the message was sent is clear to the customer, it scores far higher on relevancy — e.g., a cart-abandonment follow-up email converts at rates tens of times higher than a personalized email magazine.

#### The Shift: From Company-Initiated to Customer-Initiated

Historically, company-initiated One-to-One was the mainstream, since customer data was limited to purchase history and real-time collection was not feasible. The shift happened once infrastructure to collect and process massive customer data in real time became available: online access logs, e-commerce/in-store purchase data reflected instantly, and smartphone GPS/beacons for location. With this data, CCCM enables communication with **each individual at the optimal moment**, based on their current situation.

> Data collection requires customer consent and transparent disclosure. As the volume and variety of data grows, companies must handle personal data with great care. Earning permission requires offering clear benefits to the customer — which is only possible through a genuine customer-service mindset. (See §5 for the regulatory backdrop.)

#### "Timing One-to-One" — The New Standard

Customer attention is increasingly fragmented; even the most refined message will not land if the customer's attention is elsewhere. The goal of real-time data is to catch the moment the customer's attention is directed toward you, and deliver the right message at that instant.

> The message itself does not need to be One-to-One. **Timing is more important than content.**

**Evidence — A/B test by a U.S. travel booking site:** flight-search abandonment reminder emails sent 4 hours after the search converted ~1.5x higher than the same email sent the next day.

#### From Promotion to Customer Experience

Responding to "right now, this moment" changes is fundamentally closer to **customer service** than promotion — it moves closer to the original One-to-One goal of building long-term relationships.

**Cart abandonment email — what actually works:**

- "Don't forget your cart! 5% off now" (purchase-push)
- "Any questions? Call us anytime." + "We'll hold your item for 1 week." (service-oriented)

For a hesitating customer, service information (returns policy, stock availability, contact details) is far more relevant than a discount push — and that is what drives the higher CVR.

Future real-time data will expand beyond location to **sensing data**: GPS, accelerometers, temperature sensors, cameras, wearables, IoT devices.

- **Geofencing example**: a coupon push when a customer enters within 500m of a store — but locationalone is not enough; it must be combined with other customer data in CCCM to determine the right communication.
- **Fitbit example (via Salesforce Marketing Cloud)**: welcome message on first use, congratulations at 5,000 steps, sleep-deprivation alerts, battery-low notifications, and (future) fitness/supplement recommendations based on activity and health data. This is not promotion — it is customer experience.

### 3.3 Decisioning Layer Summary

```
Company-initiated (historical data)
  → Customer-initiated (real-time data)
    → Promotion → Customer Experience
      → Short-term ROI ↔ Long-term LTV (not mutually exclusive)
```

CCCM started from company-initiated communication using historical data, but is shifting toward customer-initiated One-to-One powered by real-time data. At the same time, its purpose is evolving from promotion to the delivery of customer experience. Customer-initiated One-to-One naturally achieves a higher A ∩ B (relevancy, §1) because it starts from the customer's context; company-initiated One-to-One requires more analytical effort to approximate that same intersection. To fully leverage CCCM, genuine — not superficial — customer-centric thinking is essential.

---

## 4 Activation Layer: Online Advertising

The activation layer delivers the decided message through a channel. Online advertising is the largest and most structurally complex activation channel.

### 4.1 Types of Online Advertising

| Ad Type | Definition |
| --- | --- |
| Listing Ads | Ads on search engine result pages (Google, Yahoo), triggered by search keywords. Also called search-linked ads. |
| Display Ads | Ads placed in ad slots on websites — banner images, video, text, etc. |
| Article Ads | Content published on a media site, persuading users by having them "read" it. |
| SNS Ads | Ads displayed on personal account screens (Twitter, Facebook, …). |
| Affiliate Ads | Individuals or companies introduce products via blogs/SNS; performance-based compensation. |
| Email Ads | Emails delivered by companies to users for sales promotion. |
| Native Ads | Ads blended naturally into web media so users do not notice them as ads; ad nature is not explicitly disclosed. |

| Ad Type | Merit | Demerit |
| --- | --- | --- |
| Listing | Reaches users with explicit needs; high CV potential; high information capacity | High operational effort/cost from keyword-level bid management |
| Display | High visibility; reaches a broad audience; effective for awareness | Low CV rate; large creative production effort |
| Article | Deep product introduction possible; easy to trigger interest | Requires multiple steps before CV since needs aren't yet explicit |
| SNS | Viral spread via likes/shares; precise attribute-based targeting | Reach limited to users with accounts on the platform |
| Affiliate | Performance-based model minimizes wasted ad spend | Risk of brand-image damage on low-credibility sites |
| Email | Direct approach; high information volume; short steps to CV | Limited to existing customers; no reach to new users |

> The intermediary in affiliate advertising is called an **Affiliate ASP**. The defining trait of native ads is that they do **not** explicitly disclose their ad nature.

### 4.2 Ad Delivery Mechanisms

| Term | Definition |
| --- | --- |
| Ad Network | Bundles multiple ad-carrying websites into a network and delivers ads to them collectively. |
| Ad Exchange | Manages multiple ad networks cross-sectionally in a unified manner — the higher-level concept above Ad Networks. |
| DSP (Demand Side Platform) | A tool for advertisers to target **people** rather than ad slots. |
| SSP (Supply Side Platform) | A tool for media to sell ad slots at higher prices and maximize revenue. |
| RTB (Real Time Bidding) | Bidding between DSP and SSP the instant a user accesses a site. |

Bidding is the process by which advertisers decide how much to pay per **impression** or **click** to win an **ad slot**. To rank higher in listing ads: raise the bid price, or increase the relevance between the search keyword and the ad. Listing ads bill on **CPC** (Cost Per Click); average CPC is driven by the number of bidding advertisers and the unit price of the advertised product.

| Category | Company | Service |
| --- | --- | --- |
| Ad Network | Google | Google Display Network |
| Ad Network | Microsoft | Microsoft Advertising |
| Ad Network | Fan Communications | nend |
| Ad Exchange | Google | DoubleClick Ad Exchange |
| Ad Exchange | Yahoo! | Yahoo! Ad Exchange |
| Ad Exchange | OpenX | OpenX Market Japan |
| DSP | MicroAd | MicroAD BLADE |
| DSP | Freak Out | Freak Out DSP |
| DSP | Platform One | MarketOne |
| SSP | Geniee | Geniee SSP |
| SSP | fluct | SSP fluct |
| SSP | United | adstir |

> **Ad Exchange bundles Ad Networks**, not the other way around. **DSP** = tool for advertisers; **SSP** = tool for media. Do not confuse these.

### 4.3 Ad Ecosystem Players

| Role | Companies |
| --- | --- |
| Listing Ad Platforms | Google (Google Ads) / Yahoo! (Yahoo! Promotional Ads) |
| SNS Platforms | Twitter / Facebook & Instagram / Pinterest |
| Article Ad Media | Toyo Keizai Online / Diamond Online / Shin R25 |
| Affiliate ASPs | Fan Communications (A8.net) / ValueCommerce / Interspace (AccessTrade) |
| Ad Agencies | CyberAgent / DAC / Opt |
| SEO Companies | Speee / PLAN-B / Willgate |

Ad agencies operate advertising on behalf of advertisers; the standard fee for outsourcing listing-ad management is **20% of ad spend**.

### 4.4 Ad Effectiveness Measurement

| Objective | Key Metrics | Definition |
| --- | --- | --- |
| ① Expand Awareness | Reach | Number of people who saw the ad |
| ① Expand Awareness | Impression | Number of times the ad was displayed |
| ① Expand Awareness | CPM | Cost per 1,000 ad impressions |
| ② Drive Site Traffic | CTR | Ratio of clicks to impressions |
| ② Drive Site Traffic | CPC | Ad cost per single click |
| ② Drive Site Traffic | PV Count | Number of times a page was rendered |
| ③ Acquire Conversions | CVR | Ratio of ad-driven visitors who converted |
| ③ Acquire Conversions | CV | Number of conversions (purchases, inquiries, …) |
| ③ Acquire Conversions | CPA | Ad cost per single conversion |
| ④ Nurture Customers | F2/F3 Conversion Rate | Ratio of first-time buyers who bought a 2nd/3rd time |
| ④ Nurture Customers | LTV | Total amount a customer invests over their lifetime |

**ROAS** = Revenue from ads ÷ Ad cost x 100% — measures revenue generated relative to advertising cost.

> Objective ③ is **"Acquire Conversions,"** not "Acquire Customers." CT (click count) ≠ CTR (click-through rate).

### 4.5 Attribution Analysis

**Attribution Analysis** evaluates **all ads that had touchpoints** on the path to conversion, not just the ad that directly led to the CV.

| Model | Description |
| --- | --- |
| First Click Model | Evaluates only the **first** ad the user touched |
| Decay Model | Prioritizes the **most recent** touchpoint (closer to CV = higher weight) |

### 4.6 SEM and SEO

| Term | Definition |
| --- | --- |
| SEM (Search Engine Marketing) | Collective term for the two approaches to reach users via search engines |
| SEO (Search Engine Optimization) | Efforts to rank one's own site higher in organic search results |
| Listing Ads | Ads in the ad slots of search results (the second pillar of SEM) |
| SEM = SEO + Listing Ads | These two approaches together constitute SEM |

SEO service providers: **Speee / PLAN-B / Willgate**.

---

## 5 Cross-Cutting Constraint: Privacy Regulation

Every layer above — what can be collected (data layer), what can be inferred and targeted (decisioning layer), and how it can be activated (activation layer) — operates inside a privacy-regulatory envelope that has tightened steadily for over a century.

| Era | Event |
| --- | --- |
| Late 19th century | Rise of mass media (Yellow Journalism); 1890 Warren & Brandeis publish their article proposing the **right to be let alone** (the origin of privacy as a legal concept) |
| 1960s | Dawn of the computer era; 1968 Charles Fried's article on the **right to control one's own information** |
| 1970s | Data-protection legislation begins to emerge worldwide |
| 1980 | OECD Guidelines (the eight Privacy Principles): (1) collection limitation, (2) data quality, (3) purpose specification, (4) use limitation, (5) security safeguards, (6) openness, (7) individual participation, (8) accountability |
| 1995 | EU Data Protection Directive; the 2012 CJEU ruling in *Google Spain* later establishes the **right to be forgotten** |
| 2003 | Japan enacts the Act on the Protection of Personal Information; grounded in Article 13 of the Japanese Constitution (the right to pursue happiness) |
| 2016 | Cambridge Analytica scandal |
| 2016 | EU General Data Protection Regulation (GDPR) |
| 2018 | California Consumer Privacy Act (CCPA) |
| 2020 | California Privacy Rights Act (CPRA); US federal-level legislation under discussion |

This regulatory trajectory is the direct cause of two shifts already noted above: the DMP/CDP-wide move from third-party to first-party, consented data (§2), and the explicit consent/disclosure requirement attached to real-time, customer-initiated One-to-One (§3).

---

## Key Takeaways

> A stack is only as valuable as the organization's ability to act on its outputs. Technology is the easy part — the harder work is building the data culture, talent, and cross-functional processes that turn segments into business results.

1. **Relevancy (§1)** is the objective function every layer below serves — a sophisticated stack that fails to be relevant is still just noise to the customer.
2. **The data layer (§2)** has moved from pseudonymous DMPs, toward identity-resolved CDPs, toward **Composable CDPs** that keep data in the company's own warehouse instead of a vendor silo — driven by the cookieless transition and warehouse maturity.
3. **The decisioning layer (§3)** is shifting from company-initiated, historical-data-driven One-to-One toward customer-initiated, real-time One-to-One, and from short-term promotion toward long-term customer experience.
4. **The activation layer (§4)**, especially programmatic display advertising, remains structurally complex (Ad Network/Exchange/DSP/SSP/RTB) but is measured through a consistent objective->metric ladder (awareness -> traffic -> conversion -> retention).
5. **Privacy regulation (§5)** is not external to this stack — it is the constraint that has shaped, and continues to reshape, what each layer above is allowed to do.
