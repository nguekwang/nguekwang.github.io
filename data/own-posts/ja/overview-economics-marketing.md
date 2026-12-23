---
title: overview-economics-marketing
genre: society
---

> `overview.md` の分割: Economics (Marketing: CCCM と One-to-One、Relevancy、DMP、オンライン広告、AI 検索への商品表示)。索引は [overview.md](../anth-overview/)。

# Economics


This page serves as a top-level knowledge base for Economics, covering foundational theories and their applications.


Sub-topics such as Marketing will be organized under this page.


## Marketing

This page serves as a knowledge base for Marketing, organized under Economics as its foundational discipline.


Topics such as One-to-One Marketing, CCCM, and related frameworks will be documented here.


## CCCM & One-to-One Marketing — Book Notes

## Overview


This page summarizes the key concepts from Section 1.3 of the book on CCCM (Cross-Channel Communication Management), covering why CCCM matters today and the foundational concept of One-to-One Marketing.


---


## 1 Why CCCM Now?


CCCM is gaining attention because achieving One-to-One communication across cross-channels has become a critical challenge in marketing strategy for many companies.


To understand CCCM, two key elements must first be clarified:

- **One-to-One**: the philosophy behind personalized customer relationships
- **Cross-Channel**: the operational framework for delivering that experience

---


## 2 One-to-One Is Not Personalization


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)


Key distinctions:

- **One-to-One Marketing**: understanding each customer's needs and preferences, delivering tailored products/services to maximize customer satisfaction and LTV (Life Time Value)
- **One-to-One Communication**: the communication methodology based on the above philosophy
- **Relationship Marketing** (foundation): building strong customer relationships to maximize long-term revenue — not just one-time purchases
> The essence of One-to-One is not just about matching content to individuals. It is about making the customer _feel_ — "they remembered me," "they chose this for me," "I was treated specially."

---


## 3 Customer Share vs. Market Share


One-to-One Marketing prioritizes **customer share** over market share.


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)



---


## 4 The Evolution (and Distortion) of One-to-One


In the ~20 years since _ONE to ONE Marketing_ was published:

- Data available on customers has expanded dramatically
- Advanced analytics and optimization technologies became accessible at low cost
- The internet and mobile devices reduced the cost of One-to-One execution significantly

As a result, One-to-One communication shifted from **LTV maximization** toward **short-term ROI maximization** (CPA, CVR).


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)


---


## 5 The Renewed Relevance of One-to-One (-> CCCM)


With the internet and social media maturity:

- The center of marketing has shifted from companies to consumers
- Consumer access to information has expanded; the information gap between companies and consumers has narrowed
- Corporate marketing messages are trusted less; reviews and reputation matter more

This is why **Customer Centric** thinking has re-emerged — building long-term relationships and maximizing LTV is once again the priority.


**CCCM is positioned as the practical framework to realize the original One-to-One concept in today's cross-channel environment.**


---


## Key Takeaway


```javascript
Original One-to-One (LTV-focused)
  → Distorted into short-term ROI tools
    → Market maturity demands return to LTV-focused relationships
      → CCCM as the modern implementation
```


The essence of marketing has not changed. AI and technology optimize the _means_ — segmentation, scenario design, content delivery — but the _goal_ remains building genuine customer relationships.


## Two Types of One-to-One

## Overview


One-to-One communication can be categorized into two fundamentally different types based on what triggers the scenario design. The key distinction lies in **who initiates** the communication.


---


## Comparison at a Glance


|                      | Company-initiated One-to-One                             | Customer-initiated One-to-One                                                      |
| -------------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **Trigger**          | Company's intent / promotion plan                        | Customer's action or situation change                                              |
| **Data used**        | Historical data (past behavior)                          | Real-time behavioral data                                                          |
| **Design approach**  | Segmentation -> Targeting -> Content optimization          | Customer journey-based scenario                                                    |
| **Relevancy**        | Medium (higher than mass, lower than customer-initiated) | High (perceived as "just for me")                                                  |
| **Operational cost** | High                                                     | Relatively lower once automated                                                    |
| **Typical examples** | RFM-based loyalty programs, cluster-targeted DMs         | Cart abandonment emails, transactional mails, push notifications based on location|


---


## 1 Two Types of One-to-One


### Company-Initiated


The company starts with a message it wants to deliver, then uses accumulated **historical customer data** to segment, target, and optimize the scenario.


**Typical flow:**

1. Define the promotion or message
2. Segment customers using historical data (e.g., RFM analysis)
3. Target the right segment
4. Optimize content per segment

**Examples:**

- Rank-up congratulation messages via loyalty programs
- Cluster-based DMs (e.g., loyal customers who love luxury brands but haven't purchased coats yet -> invite to a Burberry coat members-only sale)
- Personalized email magazine content based on purchase history

**Limitations:**

- High content production and operational cost
- Relevancy is better than mass communication, but still lower than customer-initiated
- Often perceived as a promotional push by the customer
> Even the most sophisticated segmented email is spam if it's not relevant to the customer at that moment.

### Customer-Initiated


Communication is **triggered by the customer's own action or situational change**, making it inherently more relevant.


**Typical flow:**

1. Customer takes an action (purchase, browse, location change, etc.)
2. System detects the trigger in real time
3. Contextually appropriate message is delivered automatically

**Examples:**

- Order confirmation / shipping notification emails (transactional mails)
- Follow-up emails 1 day / 3 days / 5 days after a product inquiry
- Push notification with a coupon when a customer is near a store (location-based)
- Cart abandonment follow-up email -> CVR is tens of times higher than personalized email magazines
- Travel booking site: flight fare alert -> hotel recommendation -> local event info -> weather forecast before departure

**Why it works — Relevancy:**


The concept of **relevancy** is key here. In marketing, relevancy means:

- "Meaningful to that person"
- "Matches their interest or preference"
- "Feels like it's about me"

Customer-initiated One-to-One scores high on relevancy because the reason the message was sent is **clear to the customer**. They know why they received it — and that clarity makes it feel personal, not intrusive.

> No matter how well-crafted a promotional email is, if it's not relevant to the customer, it's noise. Relevancy is the prerequisite for any marketing effect.

---


## 2 The Shift: From Company-Initiated to Customer-Initiated


Historically, company-initiated One-to-One was the mainstream, as customer data was limited to purchase history and real-time data collection was not yet feasible. Customer-initiated communication was treated as little more than transactional messaging (e.g., order confirmations).


The shift occurred when the infrastructure to **collect and process massive amounts of customer data in real time** became available:

- Online access logs -> real-time behavioral data on the web
- E-commerce and in-store purchase data -> reflected instantly in customer databases
- Smartphone GPS and beacons -> location data in real time

With this data, CCCM now enables communication with **each individual at the optimal moment**, based on their current situation.

> Data collection requires customer consent and transparent disclosure. As the volume and variety of data grows, companies must handle personal and personal data with great care. Earning permission requires offering clear benefits to the customer — which is only possible through a genuine customer service mindset.

---


## 3 "Timing One-to-One" — The New Standard


Customer attention is increasingly fragmented. Even the most refined message will not land if the customer's attention is elsewhere. The goal of real-time data is to **catch the moment when the customer's attention is directed toward you** and deliver the right message at that instant.

> The message itself does not need to be One-to-One. **Timing is more important than content.** This is what the authors call "Timing One-to-One" — a genuinely customer-centric approach.

**Evidence — A/B test by a U.S. travel booking site:**

- Sent flight search abandonment reminder emails
- Original timing: next day after search -> already impressive CVR
- Updated timing: 4 hours after search -> CVR was ~1.5x higher than next-day send

---


## 4 Real-Time Data Evolves Customer-Initiated One-to-One


Responding to "right now, this moment" changes is fundamentally closer to **customer service** than promotion. Real-time data-powered One-to-One communication moves closer to the original One-to-One concept of building long-term relationships.


**Cart abandonment email — what actually works:**

(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)

For customers who are hesitating ("Should I buy this?", "Will it be OK?"), service information (returns policy, stock availability, contact details) is far more relevant than a discount push. This is what drives higher CVR.

> If designed from a customer service perspective, even behavioral tracking that could feel intrusive becomes a welcome, helpful experience.

---


## 5 From Promotion to Customer Experience


Future real-time data will expand beyond location to **sensing data** — GPS, accelerometers, temperature sensors, cameras, wearables, IoT devices (cars, home appliances).


**Example — Geofencing:**


Sending a coupon push when a customer enters within 500m of a store. However, location data alone is not enough — it must be combined with other customer data in CCCM to determine the most appropriate communication.


**Example — Fitbit (via Salesforce Marketing Cloud):**

- Welcome message on first use
- Congratulations at 5,000 steps
- Sleep deprivation alerts
- Battery low notifications
- Future: fitness club or supplement recommendations based on activity and health data

This is not promotion — it is **customer experience**. Real-time, customer-initiated One-to-One naturally evolves in this direction.


---


## Key Takeaway


The goal of most marketing technology — including ad tech — is to identify the intersection of **what the company wants to communicate (A)** and **what the customer finds relevant (B)**, i.e., **A ∩ B**.


Customer-initiated One-to-One naturally achieves a higher A ∩ B because it starts from the customer's context. Company-initiated One-to-One requires more analytical effort to approximate that intersection.


**The direction of CCCM:**


```javascript
Company-initiated (historical data)
  → Customer-initiated (real-time data)
    → Promotion → Customer Experience
      → Short-term ROI ↔ Long-term LTV (not mutually exclusive)
```

> CCCM started from company-initiated communication using historical data, but is shifting toward customer-initiated One-to-One powered by real-time data. At the same time, its purpose is evolving from promotion to the delivery of customer experience. To fully leverage CCCM, genuine — not superficial — customer-centric thinking is essential.

## Relevancy

## Definition


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)


---


## Why Relevancy Matters


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)

The intersection of **what the company wants to communicate (A)** and **what the customer finds relevant (B)** — i.e., **A ∩ B** — is what all marketing technology, including ad tech, is designed to identify and maximize.


---


## Relevancy by Communication Type


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)



---


## Practical Implication


Relevancy is not only about **content matching** — it is equally about **timing**. The same message delivered at the wrong moment loses its relevancy entirely.


This is the foundation of the **"Timing One-to-One"** concept: even if the content is identical for all customers, delivering it at the individually optimal moment creates a One-to-One experience.


**Example — Cart abandonment email:**

(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)


## DMP — Data Management Platform

## Overview


A **Data Management Platform (DMP)** is a centralized system that collects, organizes, and activates audience data from multiple sources — enabling data-driven digital marketing at scale. This page presents a MECE-structured knowledge base on DMP, written from a global industry perspective.


---


## Part I — Fundamentals: What and Why


### What Is a DMP?


A DMP is a technology platform that integrates first-party (owned), second-party (partner), and third-party (purchased) data into a unified audience profile layer. It sits at the heart of modern data-driven marketing stacks, enabling precise targeting, personalization, and measurement.


### Core Functions

(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)

### DMP in the MarTech Landscape


The DMP occupies a distinct layer between raw data sources and execution channels. It differs from a CDP (Customer Data Platform) in that it traditionally handles pseudonymous, cookie-based data rather than resolved, identity-linked profiles — though the boundary has blurred with the cookieless transition.


---


## Part II — Player Landscape: Who


### Global DMP Providers


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)


### Stakeholder Perspectives


DMP value differs by role in the advertising ecosystem:

---


## Part III — Implementation Practice: How


### Advertiser Data Activation Steps

(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)

### Private DMP vs. Private DSP



The two are complementary: Private DMP produces the intelligence; Private DSP executes on it.


---


## Part IV — Enterprise Challenges: Obstacles


### The Reality of Big Data


Despite abundant data, most organizations face three structural problems:

(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)

### The Analytics Cycle


Effective DMP operation requires a continuous cycle: **Collect -> Unify -> Analyze -> Activate -> Measure -> Refine**. Organizations that break this cycle at any step fail to realize DMP value.


### Organizational & Talent Requirements

- **Data engineers** — pipeline construction and data quality management
- **Marketing analysts** — segment strategy and A/B test design
- **MarTech architects** — platform integration and governance
- **Organizational change** — DMP adoption often serves as a catalyst for broader data culture transformation within the company

---


## Part V — Evidence & Outlook


### Global Use Case Patterns


| Use Case                         | Description                                                                                                                                 |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Retargeting with intent modeling | Moving beyond page-visit signals to model user intent stages (awareness -> consideration -> purchase intent), improving conversion efficiency |
| Lookalike audience expansion     | Extending reach by modeling high-value customer profiles against third-party data pools                                                     |
| Cross-brand data partnerships    | Enabling inter-brand customer data exchange through consented, privacy-safe data clean rooms (e.g., AWS Clean Rooms, Google PAIR)           |
| Suppression & frequency capping  | Excluding converted users or capping impressions across channels to reduce waste                                                            |


### Industry Outlook

- **Cookieless transition** — third-party cookie deprecation is forcing DMP strategies to pivot toward first-party data and identity resolution (UID2, RampID, ID5, etc.)
- **CDP convergence** — the DMP/CDP boundary continues to collapse as vendors build unified platforms combining real-time identity with audience activation
- **Data clean rooms** — privacy-preserving collaboration environments (Google PAIR, Amazon Marketing Cloud, Meta Advanced Analytics) are emerging as the successor model to traditional third-party data sharing
- **Regulatory pressure** — GDPR (EU), CCPA/CPRA (US), PDPA (Southeast Asia), LGPD (Brazil), and other regional frameworks are reshaping data collection and activation norms globally
- **AI-powered segmentation** — ML-driven lookalike modeling, propensity scoring, and predictive audience building are becoming standard DMP functionality

---


## Key Takeaways

> A DMP is only as valuable as the organization's ability to act on its outputs. Technology is the easy part — the harder work is building the data culture, talent, and cross-functional processes that turn segments into business results.

## Online Advertising — Concept Study Note

## Overview


This note organizes the key concepts of online advertising in a concept-first structure, covering ad types, delivery mechanisms, ecosystem players, measurement frameworks, attribution analysis, and SEM/SEO.


---


## 1 Types of Online Advertising


### Definitions


| Ad Type       | Definition                                                                                                                  |
| ------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Listing Ads   | Ads displayed on search engine result pages (Google, Yahoo), triggered by search keywords. Also known as search-linked ads. |
| Display Ads   | Ads placed in ad slots on websites. Supports various formats: banner images, video, text, etc.                              |
| Article Ads   | Ads where content is published on a media site, persuading users by having them "read" it.                                  |
| SNS Ads       | Ads displayed on personal account screens of platforms such as Twitter and Facebook.                                        |
| Affiliate Ads | Ads where individuals or companies introduce products via blogs or SNS. Performance-based compensation model.               |
| Email Ads     | Emails delivered by companies to users for sales promotion purposes.                                                        |
| Native Ads    | Ads blended naturally into web media so users do not notice them as ads. Ad nature is not explicitly disclosed.             |


### Merits and Demerits


| Ad Type   | Merit                                                                           | Demerit                                                                   |
| --------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Listing   | Reaches users with explicit needs; high CV potential; high information capacity | High operational effort and cost due to keyword-level bid management      |
| Display   | High visibility; reaches a broad audience; effective for awareness              | Low CV rate; large creative production effort required                    |
| Article   | Deep product introduction possible; easy to trigger interest                    | Requires multiple steps before CV since users' needs are not yet explicit |
| SNS       | Viral spread via likes/shares; precise targeting using attribute data           | Reach is limited to users who have accounts on the platform               |
| Affiliate | Performance-based model minimizes wasted ad spend for advertisers               | Risk of brand image damage if ads appear on low-credibility sites         |
| Email     | Direct approach to target; high information volume; short steps to CV           | Limited to existing customers; cannot expand awareness to new users       |


### Key Pitfalls

- The intermediary company in affiliate advertising is called an **Affiliate ASP** (not "Affiliater ASP" — this is incorrect).
- The defining characteristic of native ads is that **they do not explicitly disclose their ad nature**.

---


## 2 Ad Delivery Mechanisms


### Ecosystem Players


| Term                       | Definition                                                                                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ad Network                 | A mechanism that bundles multiple ad-carrying websites into a network and delivers ads to them collectively.                                      |
| Ad Exchange                | A mechanism that manages multiple ad networks cross-sectionally in a unified manner. (Ad Exchange is the higher-level concept above Ad Networks.) |
| DSP (Demand Side Platform) | A tool for advertisers to target **people** rather than ad slots. Used by the advertiser side.                                                    |
| SSP (Supply Side Platform) | A tool that helps media sell their ad slots at higher prices to maximize revenue. Used by the media side.                                         |
| RTB (Real Time Bidding)    | A mechanism in which bidding between DSP and SSP takes place **the instant a user accesses a site**.                                              |


### Bidding Mechanism


| Item                                | Detail                                                                                                                                              |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| What is bidding?                    | The process by which advertisers decide how much to pay per **impression** or **click** to win an **ad slot** held by media.                        |
| How to rank higher in listing ads ① | Raise the bid price                                                                                                                                 |
| How to rank higher in listing ads ② | Increase the relevance between the search keyword and the ad                                                                                        |
| Listing ad billing model            | CPC (Cost Per Click). The average CPC is influenced by two factors: the number of advertisers bidding and the unit price of the product advertised. |


### Companies and Services by Player Type


(この節の一部の段落は [martech-landscape.md](../../../ja/blog/overview-economics-marketing/) と重複するため削除した。重複分は martech-landscape.md を参照。)


### Key Pitfalls

- Relationship between Ad Network and Ad Exchange: **Ad Exchange bundles Ad Networks**, not the other way around.
- DSP = tool for **advertisers**; SSP = tool for **media**. Do not confuse these.

---


## 3 Ad Ecosystem Players


### Key Companies by Role


| Role                 | Companies                                                                                |
| -------------------- | ---------------------------------------------------------------------------------------- |
| Listing Ad Platforms | Google (Google Ads) / Yahoo! (Yahoo! Promotional Ads)                                    |
| SNS Platforms        | Twitter / Facebook & Instagram / Pinterest                                               |
| Article Ad Media     | Toyo Keizai (Toyo Keizai Online) / Diamond Inc. (Diamond Online) / Cybernow (Shin R25)   |
| Affiliate ASPs       | Fan Communications (`[A8.net](http://a8.net/)`) / ValueCommerce / Interspace (AccessTrade) |
| Ad Agencies          | CyberAgent / DAC / Opt                                                                   |
| SEO Companies        | Speee / PLAN-B / Willgate                                                                |


### Ad Agency Role and Compensation


Ad agencies operate advertising on behalf of advertisers. The standard fee for outsourcing listing ad management is **20% of the ad spend**.


---


## 4 Ad Effectiveness Measurement


### Four Advertising Objectives and KPIs


| Objective             | Key Metrics           | Definition                                                              |
| --------------------- | --------------------- | ----------------------------------------------------------------------- |
| ① Expand Awareness    | Reach                 | Number of people who saw the ad                                         |
| ① Expand Awareness    | Impression            | Number of times the ad was displayed to users                           |
| ① Expand Awareness    | CPM                   | Cost per 1,000 ad impressions                                           |
| ② Drive Site Traffic  | CTR                   | Ratio of clicks to impressions                                          |
| ② Drive Site Traffic  | CPC                   | Ad cost per single click                                                |
| ② Drive Site Traffic  | PV Count              | Number of times a page was rendered in a browser                        |
| ③ Acquire Conversions | CVR                   | Ratio of ad-driven visitors who completed a conversion                  |
| ③ Acquire Conversions | CV                    | Number of conversions (purchases, inquiries, etc.) via the ad           |
| ③ Acquire Conversions | CPA                   | Ad cost per single conversion acquired                                  |
| ④ Nurture Customers   | F2/F3 Conversion Rate | Ratio of first-time buyers who went on to make a 2nd or 3rd purchase    |
| ④ Nurture Customers   | LTV                   | Total amount a single customer invests in a company over their lifetime |


### ROAS Analysis


| Item             | Detail                                                                                       |
| ---------------- | -------------------------------------------------------------------------------------------- |
| What is ROAS?    | An analysis method that measures how much revenue is generated relative to advertising cost. |
| Formula          | Revenue from ads ÷ Ad cost x 100%                                                            |
| Full name of LTV | Life Time Value                                                                              |


### Key Pitfalls

- Objective ③ is **"Acquire Conversions"**, not "Acquire Customers." Do not confuse these.
- CT vs. CTR: CT = number of clicks; CTR = click-through rate (ratio). Do not mix them up.

---


## 5 Attribution Analysis


### Concept


| Term                 | Definition                                                                                                                       |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Attribution Analysis | A method that evaluates **all ads that had touchpoints** on the path to conversion, not just the ad that directly led to the CV. |
| Keyword A            | Direct (or: "ultimately") — the ad that directly drove the CV                                                                    |
| Keyword B            | Touchpoint (or: "contact") — all ads touched on the path to CV                                                                   |


### Attribution Models


| Model             | Description                                                                              |
| ----------------- | ---------------------------------------------------------------------------------------- |
| First Click Model | Evaluates only the **first** ad with which the user had a touchpoint                     |
| Decay Model       | Evaluates ads **prioritizing the most recent touchpoint** (closer to CV = higher weight) |


---


## 6 SEM and SEO


### Definitions and Structure


| Term                             | Definition                                                                 |
| -------------------------------- | -------------------------------------------------------------------------- |
| SEM (Search Engine Marketing)    | The collective term for two approaches to reach users via search engines   |
| SEO (Search Engine Optimization) | Efforts to rank one's own site higher in organic search results            |
| Listing Ads                      | Ads displayed in the ad slots of search results (the second pillar of SEM) |
| SEM = SEO + Listing Ads          | These two approaches together constitute SEM                               |


### SEO Service Providers


Key companies: **Speee / PLAN-B / Willgate**


Labor Market


Stock Market


Commodity Market


## AIに自社商品を表示されるようにする
- Generative Engine Optimization
- Answer Engine Optimization

主な施策
コンテンツの権威性を高める

専門性の高いロングフォームコンテンツの作成
一次情報・独自データ・事例の公開
著者情報・会社概要の充実（E-E-A-T）

構造化データの整備

Schema.org マークアップの実装
FAQ形式のコンテンツ
明確な見出し構造（H1/H2/H3）

被参照・被引用の強化

業界メディアやニュースサイトへの掲載
プレスリリース配信
Wikipedia・業界Wikiへの掲載

AI向けのクローラビリティ

llms.txt ファイルの設置（新しい取り組み）
robots.txt でAIクローラーをブロックしない設定

高校の文系科目を本質に即して再編成する1f286128c9891f286128c989160EF056D24D9B906DEA165450777E160EF056D24D9B906DEA165450777Eこの記事の背景5810e862875e4928bf71272f22e444d55810e862875e4928bf71272f22e444d5筆者は、日本史・世界史で大学受験をし、大学に入ってから専門書等で地理・公民に該当する学術領域を学んでいる。その中で日本の高校の科目の分類がかなり“いびつ”だったと思うようになった。そこで、より本質的な教科の設定を試みる。本質的であるということは、学習が効率的になるということも意味する。4e61433ca630454dbd121ee6df0adb764e61433ca630454dbd121ee6df0adb76この記事の目的2fc14513dd4709b4a9d80e0592266c2fc14513dd4709b4a9d80e0592266cこの記事の仮想目的は、文系選択をした高校生に、効率よく外国語科・国語科・社会科の全科目を学ばせることとする。また、それは大学の“学問”への接続を容易にするだろうし、それぞれの学問への解像度を高めることで路選択にも好影響を与えることが期待できる。a28bca3e718549e78623afd1c9cb5c98a28bca3e718549e78623afd1c9cb5c98実際に考案した科目分類d4c9dc2b5dd2483ab9e236cacd6590afd4c9dc2b5dd2483ab9e236cacd6590afまず科目名を、「人文・社会」とする。また、それは以下の三つに大分される。　old9da6eb8ce714876a6a8d39c451de222d9da6eb8ce714876a6a8d39c451de222liba86db2c3f3940598fd4370f098b07ba86db2c3f3940598fd4370f098b07ディシプリンf54d57df51d642ffb5586f6dac1e00f8f54d57df51d642ffb5586f6dac1e00f8ケーススタディ85259ee797364e4eb59d81a721927fe685259ee797364e4eb59d81a721927fe6フィロソフィーol0494ab1286234b119f06b670f4c90494ab1286234b119f06b670f4c9ディシプリンここでディシプリンとは「地域や時代を超えて共通する理論」のようなものだ。0e89760654924242b4895d8441428ccf0e89760654924242b4895d8441428ccfケーススタディケーススタディとはある特定の時代や地域における人文学的社会科学的な調査のことである。　cb269c1af737449b82d21822b9bdc4cb269c1af737449b82d21822b9bdc4フィロソフィーフフィロフィロソフィーとは「人間とは」「学問とは」「美しさとは」「認識とは」「善く生きるとは」などの根源的な問いにこうさつこれまでの哲学者などの言説を網羅的にf7f96e0c6a394e4893b36ae1ed7b34f0f7f96e0c6a394e4893b36ae1ed7b34f0教養・理論1aa2292fc6bd45c79c6193e196eca21aa2292fc6bd45c79c6193e196eca2h3C000047325FE46FAA4F41E6D048797F3C000047325FE46FAA4F41E6D048797F3理論実践の対立h3ul8AC0E6497D4497A1349F4A8DB25BA08AC0E6497D4497A1349F4A8DB25BA0li1D60EF65D6574AD48C1406994727DD0E1D60EF65D6574AD48C1406994727DD0E系統地理学と経済学の理論的な範囲8F29EBA7D64FD7A905509C3A2355B48F29EBA7D64FD7A905509C3A2355B4ul21065532060655320531215532060655320531215532E9AB98E6A0A1E381AEE69687E7B3BBE7A791E79BAEE38292E69CACE8B3AAE381ABE58DB3E38197E381A6E5868DE7B7A8E68890E38199E3828B

## B2B MarTech Landscape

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
