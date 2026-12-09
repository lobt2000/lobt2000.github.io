import type { Role } from './types'

/** Experience ordered current-first; synced from CV (Dec 9, 2026). */
export const experience: Role[] = [
  {
    id: 'binariks-senior-fe',
    company: 'Binariks',
    title: 'Senior Frontend Developer',
    location: 'Lviv, Ukraine · Remote',
    period: 'August 2026 – Present',
    employment: 'Full-time',
    summary:
      'Take AI-generated client prototypes to production and build Shopify commerce integrations — bridging vibe-coded features into a stable product with shared LLM project context.',
    responsibilities: [
      'WIZDI (since Jul 2026): take features the client generates with AI assistants (Cursor, Claude) and bring them to production — refactor structure, add types and error handling, connect to existing APIs, auth, roles and database, ship.',
      'Act as the bridge between AI-generated prototypes and a stable product used by non-technical people.',
      'Shopify / CardSnacks (since Sep 2026): merchant Admin (Polaris), theme Liquid embeds, webhooks/orders, delivery flows (email/SMS/QR), prod vs staging app deploys.',
      'Maintain a per-project LLM wiki (architecture, conventions, deployment, pitfalls) so AI agents and teammates share the same context.',
    ],
    relatedProjectIds: ['wizdi', 'cardsnacks'],
  },
  {
    id: 'binariks-fe-mid',
    company: 'Binariks',
    title: 'Middle Frontend Developer',
    location: 'Lviv, Ukraine · Remote',
    period: 'November 2025 – July 2026',
    employment: 'Full-time',
    summary:
      'US-based client work on a custom Angular framework and reusable libraries, with CI/CD ownership and support-project leadership.',
    responsibilities: [
      'Co-developed a custom Angular framework that renders complex interfaces and application layers dynamically from API-provided JSON.',
      'Built reusable component libraries shared across projects and set up CI/CD pipelines in Azure DevOps independently.',
      'Implemented core features from early prototypes in plain JavaScript, working AI-first with Cursor agents and joining design and feature discussions.',
      'Led maintenance of two support projects: direct client communication, requirements, troubleshooting and releases.',
      'Wrote detailed tickets for front-end and back-end teams, speeding up bug fixing and feature delivery.',
    ],
    relatedProjectIds: ['maltzah', 'aleph', 'medvisit', 'admin-tool'],
  },
  {
    id: 'botsi-fs',
    company: 'Botsi (SwytApp)',
    title: 'Middle Full-Stack Developer',
    location: 'Remote',
    period: 'March 2026 – August 2026',
    employment: 'Contract',
    summary:
      'Full-stack delivery across Angular and NestJS for Paywall Builder and monetization — UI, REST APIs, PostgreSQL/TypeORM, billing integrations and ClickHouse analytics.',
    responsibilities: [
      'Delivered features end to end across Angular and NestJS for the Paywall Builder and monetization flows: UI, REST APIs and PostgreSQL models (TypeORM).',
      'Built product areas for products and placements, A/B testing and AI pricing configuration.',
      'Worked with analytics and event data, including ClickHouse-backed metrics, for dashboards and product insights.',
      'Integrated Stripe, App Store and Google Play billing, and analytics/MMP providers.',
    ],
    relatedProjectIds: ['botsi'],
  },
  {
    id: 'botsi-fe',
    company: 'Botsi (SwytApp)',
    title: 'Senior Frontend Developer',
    location: 'Remote',
    period: 'February 2025 – January 2026',
    employment: 'Full-time',
    summary:
      'Senior front-end on a SaaS monetization platform for mobile teams: subscriptions, paywalls, pricing, promotions, analytics, A/B testing and RBAC without app updates.',
    responsibilities: [
      'Extended Paywall Builder flows for flexible offer configuration (Angular, TypeScript, RxJS).',
      'Worked daily in the language of conversion, revenue and A/B experiments alongside product and backend teams.',
      'Found and fixed UI performance bottlenecks, improving responsiveness and load time.',
      'Reviewed and approved pull requests against Angular best practices.',
    ],
    relatedProjectIds: ['botsi'],
  },
  {
    id: 'binariks-fs',
    company: 'Binariks',
    title: 'Middle Full-Stack Software Engineer',
    location: 'Lviv, Ukraine · Remote',
    period: 'January 2025 – November 2025',
    employment: 'Contract',
    summary:
      'Front end for GHOUSE — construction configuration platform with catalogues, interactive customization and real-time cost calculation (React, Next.js, MUI, Medusa, Supabase, Prisma).',
    responsibilities: [
      'Built the front end of a construction configuration platform — catalogues, interactive home customization and real-time project cost calculation (React, Next.js, MUI).',
      'Integrated Medusa commerce workflows and Supabase auth and data, with Prisma on the data layer.',
    ],
    relatedProjectIds: ['ghouse'],
  },
  {
    id: 'binariks-angular-path',
    company: 'Binariks',
    title: 'Trainee → Junior → Middle Angular Software Engineer',
    location: 'Lviv, Ukraine · Remote',
    period: 'February 2021 – January 2025',
    employment: 'Full-time',
    summary:
      'Built and maintained production Angular and React apps across healthcare, delivery and manufacturing; migrations, admin tooling, REST/WebSocket integrations and production support.',
    responsibilities: [
      'Built and maintained production Angular and React apps across healthcare, delivery and manufacturing domains.',
      'Migrated legacy AngularJS features to modern Angular (EatStreat).',
      'Delivered booking flows, admin panels and specialized tooling; integrated REST and WebSocket APIs and external platforms.',
      'Wrote unit and integration tests (Jasmine, Protractor) and supported live production releases.',
    ],
    relatedProjectIds: [
      'maltzah',
      'eatstreat',
      'wizdi',
      'aleph',
      'medvisit',
      'admin-tool',
    ],
  },
]
