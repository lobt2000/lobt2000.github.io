# Bohdan Kolodii
Senior Frontend / Full-Stack Engineer · Angular · React · TypeScript · Shopify

Lviv, Ukraine | Open to Remote
bkolodiy20013@gmail.com | +38 097 130 2656
LinkedIn: https://ua.linkedin.com/in/bohdan-kolodiy-2907011b4
GitHub: https://github.com/lobt2000
Portfolio: https://lobt2000.github.io/

---

## Professional Summary

Senior Frontend / Full-Stack Engineer with 5+ years of production experience in TypeScript, Angular, React and Node.js. Currently on **WIZDI**, turns AI-generated prototypes from a vibe-coding client into production features — refactor, types, error handling, APIs, auth, roles and database — and on **CardSnacks** ships Shopify merchant Admin (Polaris), Liquid storefront embeds, webhooks/orders and delivery flows. Ships personal **Expo / React Native** Android apps (**AniTube Personal**, **grocery-cards**). Builds LLM-powered tools: cross-site product matching with Gemini API, a multimodal virtual try-on pipeline, and structured catalog scrapers. Works AI-native every day with Cursor and Claude Code, keeping a per-project LLM wiki as shared context for agents and the team.

## Skills

AI & LLM: Gemini API, prompt engineering, structured output (JSON), multimodal image generation, AI-assisted development (Cursor incl. cloud agents, Claude Code), LLM wiki / agent context

Languages: TypeScript, JavaScript, HTML5, CSS3, SCSS/SASS/LESS, Python (basic), C# (basic)

Front-End: Angular, React, React Native, Expo, Next.js, Remix, Ionic, RxJS, NgRx, Redux/RTK, Angular Material, MUI, Polaris, Bootstrap, Web Workers, Chart.js, Amcharts

Back-End: Node.js, NestJS, Fastify, Express, REST, WebSockets, JWT, Firebase, Medusa, Shopify (Admin GraphQL, Liquid, webhooks), Stripe

Data: PostgreSQL, MongoDB, MySQL, SQL Server, Redis, ClickHouse, Supabase, Prisma, TypeORM

Delivery: Git, Docker, GitHub Actions, Azure DevOps, AWS, CI/CD, Jasmine, Protractor

## Experience

### Binariks — Lviv, Ukraine · Remote | February 2021 – Present

**Senior Frontend Developer** | Full-time | August 2026 – Present
- WIZDI (since Jul 2026): take features the client generates with AI assistants (Cursor, Claude) and bring them to production — refactor structure, add types and error handling, connect to existing APIs, auth, roles and database, ship.
- Act as the bridge between AI-generated prototypes and a stable product used by non-technical people.
- Shopify / CardSnacks (since Sep 2026): merchant Admin (Polaris), theme Liquid embeds, webhooks/orders, delivery flows (email/SMS/QR), prod vs staging app deploys.
- Maintain a per-project LLM wiki (architecture, conventions, deployment, pitfalls) so AI agents and teammates share the same context.

**Middle Frontend Developer** | Full-time | November 2025 – July 2026
- US-based client: co-developed a custom Angular framework that renders complex interfaces and application layers dynamically from API-provided JSON.
- Built reusable component libraries shared across projects and set up CI/CD pipelines in Azure DevOps independently.
- Implemented core features from early prototypes in plain JavaScript, working AI-first with Cursor agents and taking part in design and feature discussions.
- Led maintenance of two support projects: direct client communication, requirements, troubleshooting and releases.
- Wrote detailed tickets for front-end and back-end teams, speeding up bug fixing and feature delivery.

**Middle Full-Stack Software Engineer** | Contract | January 2025 – November 2025
- GHOUSE: built the front end of a construction configuration / commerce platform — catalogues, interactive home customization and real-time project cost calculation (React, Next.js, MUI).
- Integrated Medusa commerce workflows and Supabase auth and data, with Prisma on the data layer.

**Trainee → Junior → Middle Angular Software Engineer** | Full-time | February 2021 – January 2025
- Built and maintained production Angular and React apps across healthcare, delivery and manufacturing domains.
- Migrated legacy AngularJS features to modern Angular (EatStreat).
- Delivered booking flows, admin panels and specialized tooling; integrated REST and WebSocket APIs and external platforms.
- Wrote unit and integration tests (Jasmine, Protractor) and supported live production releases.

### Botsi (SwytApp) — Remote | February 2025 – August 2026

**Middle Full-Stack Developer** | Contract | March 2026 – August 2026
- Delivered features end to end across Angular and NestJS for the Paywall Builder and monetization flows: UI, REST APIs and PostgreSQL models (TypeORM).
- Built product areas for products and placements, A/B testing and AI pricing configuration.
- Worked with analytics and event data, including ClickHouse-backed metrics, for dashboards and product insights.
- Integrated Stripe, App Store and Google Play billing, and analytics/MMP providers.
- Stack: Angular, NestJS, TypeScript, RxJS, PostgreSQL, TypeORM, Redis, ClickHouse.

**Senior Frontend Developer** | Full-time | February 2025 – January 2026
SaaS monetization platform for mobile teams: subscriptions, paywalls, pricing, promotions, analytics, A/B testing and role-based access without app updates.
- Extended Paywall Builder flows for flexible offer configuration (Angular, TypeScript, RxJS).
- Worked daily in the language of conversion, revenue and A/B experiments alongside product and backend teams.
- Found and fixed UI performance bottlenecks, improving responsiveness and load time.
- Reviewed and approved pull requests against Angular best practices.

## Mobile Projects

### AniTube Personal — Anime Tracker (Android)
Expo · React Native · TypeScript · SQLite · WebView · Notifications
Personal sideload app for anitube.in.ua: track ongoing titles, NEW badges, local notifications on new episodes, in-app WebView watch, history and simple recommendations.
- Pull-to-refresh + best-effort background fetch; add by URL or site search.
- Metadata tracking on device; playback stays on AniTube pages via WebView.

### grocery-cards — Silpo / ATB Loyalty Wallet (Android)
Expo · React Native · TypeScript · SQLite · SecureStore · OAuth PKCE · QR/barcode
Personal checkout wallet: Silpo + ATB loyalty codes at the till (fullscreen QR/barcode + brightness), Silpo OAuth for card payload, ATB paste-for-now, on-device SQLite for purchase-history sync later.
- Dual-card home screen optimized for till scanning.
- Receipts/items schema ready for “often buy ↔ promo” matching once APIs sync.

## AI Projects

### ua-pricewatch — Cross-Site Product Matching
Gemini API · TypeScript · Prompt engineering · Structured JSON
Paste a product link from a Ukrainian electronics store and the tool finds the same product on other stores to compare prices.
- Collects product data from external sites and normalizes it for comparison.
- Uses Gemini API to interpret messy product titles and match the same model across stores with different naming.

### club4catalog — Subscription Catalog Scraper
Python · Playwright · CDP · CSV export
Personal tooling for Club 4 Paws: scrape and normalize subscription-eligible products into structured CSV (per-variant rows, subscription flag, availability).
- Built a Python CLI scraper with Playwright and CDP browser automation.
- Handles Cloudflare challenges via real Chrome CDP sessions.

### Virtual Try-On — Multimodal Image Pipeline
Multimodal image generation · TypeScript
Upload a photo of yourself and a photo of a garment; the app generates an image of you wearing it, fitted to your body.
- Built the full flow: image upload, request to an image generation model, result display.

## Selected Projects

**WIZDI — Interactive Learning Platform** · Jul 2026 – Present · Angular, ASP.NET Core, EF Core, .NET, SQL Server, MongoDB, Redis, Node.js, xAPI, LRS, SOA
Leading interactive learning environment for teachers and students (Israel): hybrid activities, tools, materials and traditional study methods; iframe integrations with external exercise platforms; roles and permissions for controlled access.
Currently take AI-generated prototypes from a vibe-coding client (Cursor, Claude) to production — structure, types, error handling, APIs, auth, roles and database — and maintain a per-project LLM wiki for shared agent/team context.

**CardSnacks — Shopify Commerce App** · Sep 2026 – Present · Remix, React, Shopify Admin GraphQL, Polaris, Liquid
Personalized greeting cards and delivery flows: merchant Admin UI, theme Liquid embed, webhooks/orders, QR/email/SMS delivery, prod vs staging deploys.

**Botsi — SaaS Monetization Dashboard** · Feb 2025 – Aug 2026 · Angular, NestJS, TypeORM, PostgreSQL, ClickHouse, Stripe
Subscriptions, paywalls, pricing, A/B testing and RBAC; full-stack Paywall Builder and billing integrations.

**GHOUSE — Construction Configuration Platform** · Jan 2025 – Nov 2025 · React, Next.js, Prisma, Medusa, Supabase
Catalogues, interactive home customization and real-time project cost calculation; Medusa commerce workflows and Supabase auth and data.

**The Money — Fintech, full-stack** · Jun 2024 – Oct 2024 · Node.js, Fastify, TypeScript, Angular, PostgreSQL, Docker, JWT
E-wallet and P2P transfers built end to end: registration, frozen-funds transfers, transaction lifecycle, real-time chat, PostgreSQL schema and Dockerized CI.

**EatStreat — Restaurant Delivery** · AngularJS, Angular, Ionic, NgRx, AWS
iPad ordering platform; migrated legacy AngularJS features to Angular.

## Education

**MSc in Computer Engineering** — Lviv Polytechnic National University · Sep 2022 – Dec 2023

**BSc in Computer Engineering** — Lviv Polytechnic National University · Sep 2018 – Jun 2022

## Languages

Ukrainian — Native · English — Upper-Intermediate (B2)
