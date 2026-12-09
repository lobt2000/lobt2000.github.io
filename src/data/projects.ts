import type { Project } from './types'

export const projects: Project[] = [
  {
    id: 'botsi',
    title: 'Botsi',
    period: 'February 2025 – August 2026',
    domain: 'SaaS',
    summary:
      'SaaS dashboard for mobile teams to manage monetization — subscriptions, paywalls, pricing models, promotions, analytics, A/B testing, and RBAC — without shipping app updates.',
    tech: [
      'Angular',
      'TypeScript',
      'RxJS',
      'Angular Material',
      'NestJS',
      'PostgreSQL',
      'TypeORM',
      'Redis',
      'ClickHouse',
      'Stripe',
      'REST API',
      'WebSockets',
      'AWS',
    ],
    highlights: [
      'Extended Paywall Builder for flexible offer configuration.',
      'Delivered full-stack monetisation features (Angular + NestJS / PostgreSQL / TypeORM).',
      'Built A/B testing and AI pricing configuration product areas.',
      'Integrated Stripe, store billing, and ClickHouse-backed analytics.',
    ],
    source: 'work',
    featured: true,
  },
  {
    id: 'cardsnacks',
    title: 'CardSnacks',
    period: 'September 2026 – Present · Binariks',
    domain: 'Commerce',
    summary:
      'Shopify commerce app for personalized greeting cards and delivery flows — merchant Admin, storefront embed, webhooks/orders, and multi-channel delivery.',
    tech: [
      'Shopify',
      'Remix',
      'React',
      'TypeScript',
      'Polaris',
      'Admin GraphQL',
      'Liquid',
      'Webhooks',
    ],
    highlights: [
      'Built merchant Admin UI with Polaris and Admin GraphQL.',
      'Theme Liquid embed for storefront integration.',
      'Webhooks/orders pipelines and QR/email/SMS delivery with prod vs staging app deploys.',
    ],
    source: 'work',
    featured: true,
  },
  {
    id: 'ghouse',
    title: 'GHOUSE',
    period: 'January 2025 – November 2025 · Binariks',
    domain: 'Commerce',
    summary:
      'Construction configuration / commerce platform connecting building companies with customers — product catalogues, interactive home customization, and real-time project cost calculation.',
    tech: ['React', 'Next.js', 'MUI', 'Prisma', 'Medusa', 'Supabase'],
    highlights: [
      'Built the front end — catalogues, interactive home customization and real-time project cost calculation.',
      'Integrated Medusa commerce workflows and Supabase auth and data.',
      'Used Prisma on the data layer for configuration and cost flows.',
    ],
    source: 'work',
    featured: true,
  },
  {
    id: 'money',
    title: 'The Money',
    period: 'June 2024 – October 2024',
    domain: 'Fintech',
    summary:
      'Full-stack fintech PDP for personal finance and P2P transfers — unique e-wallets, deposits and withdrawals to virtual cards, transaction lifecycle, and in-app chat.',
    tech: [
      'Node.js',
      'Fastify',
      'TypeScript',
      'Angular',
      'PostgreSQL',
      'Docker',
      'RxJS',
      'JWT',
    ],
    highlights: [
      'Architected e-wallet registration with email verification.',
      'Implemented frozen-funds P2P flow and transaction status management.',
      'Built real-time chat tied to wallet IDs for secure transaction discussion.',
      'Designed PostgreSQL schema with seeding and cascading integrity rules.',
      'Containerized Fastify + Angular with CI lint/test gates.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'anitube-personal',
    title: 'AniTube Personal',
    period: 'November 2026 – Present',
    domain: 'Mobile',
    summary:
      'Personal Android (Expo) helper for anitube.in.ua — track ongoing titles, local notifications on new episodes, in-app WebView watch, and simple recommendations.',
    tech: [
      'Expo',
      'React Native',
      'TypeScript',
      'SQLite',
      'WebView',
      'Push notifications',
      'Background fetch',
    ],
    highlights: [
      'Built sideload-only Expo/React Native Android app with ongoing list, NEW badges, and site search/add-by-URL.',
      'Local notifications + best-effort background fetch when episode counts increase.',
      'In-app WebView playback plus history and “For You” recommendations from similar titles.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'grocery-cards',
    title: 'grocery-cards',
    period: 'December 2026 – Present',
    domain: 'Mobile',
    summary:
      'Personal Android (Expo) checkout wallet for Silpo + ATB — loyalty QR/barcodes at the till, SecureStore credentials, and on-device SQLite ready for purchase-history sync.',
    tech: [
      'Expo',
      'React Native',
      'TypeScript',
      'SQLite',
      'SecureStore',
      'OAuth PKCE',
      'QR / barcode',
    ],
    highlights: [
      'Dual-card checkout UI with fullscreen QR/barcode and raised brightness.',
      'Silpo OAuth (PKCE) → loyalty card payload; ATB paste-for-now; tokens in SecureStore.',
      'SQLite receipts/items schema for later “often buy ↔ promo” matching once APIs sync.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'ua-pricewatch',
    title: 'ua-pricewatch',
    period: 'January 2026 – Present',
    domain: 'AI',
    summary:
      'Paste a product link from a Ukrainian electronics store and the tool finds the same product on other stores to compare prices.',
    tech: ['Gemini API', 'TypeScript', 'Prompt engineering', 'Structured JSON'],
    highlights: [
      'Collects product data from external sites and normalizes it for comparison.',
      'Uses Gemini API to interpret messy product titles and match the same model across stores with different naming.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'club4catalog',
    title: 'club4catalog',
    period: 'September 2026 – October 2026',
    domain: 'AI',
    summary:
      'Personal tooling for Club 4 Paws: scrape and normalize subscription-eligible products into structured CSV (per-variant rows, subscription flag, availability).',
    tech: ['Python', 'Playwright', 'CDP', 'CSV export'],
    highlights: [
      'Built a Python CLI scraper with Playwright and CDP browser automation.',
      'Handles Cloudflare challenges via real Chrome CDP sessions.',
      'Exports structured catalog data for subscription assortment analysis.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'virtual-try-on',
    title: 'Virtual Try-On',
    period: 'March 2026 – August 2026',
    domain: 'AI',
    summary:
      'Upload a photo of yourself and a photo of a garment; the app generates an image of you wearing it, fitted to your body.',
    tech: ['Multimodal image generation', 'TypeScript', 'Image upload pipeline'],
    highlights: [
      'Built the full flow: image upload, request to an image generation model, result display.',
      'End-to-end multimodal pipeline from user photos to generated try-on output.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'pc-checkers',
    title: 'PC-checkers',
    period: 'November 2024 – December 2024',
    domain: 'Realtime',
    summary:
      'Remote monitoring and control system for a PC — live process view, system status, and real-time actions through a mobile-friendly client.',
    tech: ['Angular', 'Ionic', 'Node.js', 'Fastify', 'Python', 'WebSockets'],
    highlights: [
      'Built Angular + Ionic UI for processes, status, and remote control.',
      'Implemented Node.js + Fastify bridge with WebSocket messaging.',
      'Connected a Python WebSocket client on the monitored machine.',
    ],
    source: 'personal',
    featured: true,
  },
  {
    id: 'talenttrace',
    title: 'TalentTrace',
    period: 'June 2023 – November 2023',
    domain: 'HR',
    summary:
      'Full-stack HR platform for managing candidates and internal employees — objective evaluation, skill/potential assessment, ranked selection database, and meeting workflows.',
    tech: ['TypeScript', 'Angular', 'Node.js', 'PostgreSQL'],
    highlights: [
      'Supported ranked candidate databases for vacancy matching.',
      'Enabled skill assessments and internal employee meeting flows.',
    ],
    source: 'personal',
  },
  {
    id: 'kindergarten',
    title: 'Kindergarten',
    period: 'June 2022 – November 2022',
    domain: 'Civic',
    summary:
      'Platform helping parents discover kindergartens and communicate with representatives — especially useful for facilities without their own websites.',
    tech: ['TypeScript', 'Angular', 'Node.js'],
    highlights: [
      'Designed an accessible information hub for kindergarten profiles.',
      'Focused on parent↔institution communication flows.',
    ],
    source: 'personal',
  },
  {
    id: 'maltzah',
    title: 'Maltzah — CloudCollector',
    period: 'Binariks',
    domain: 'Ops',
    summary:
      'Internal carpet manufacturing OPS system covering orders, production, payments, delivery, roles/permissions, and multi-image design configuration.',
    tech: [
      'Angular',
      'RxJS',
      'Angular Material',
      'Jasmine',
      'Laravel',
      'ImageMagick',
      'Redis',
      'SQS',
      'MySQL',
      'AWS',
      'Pulumi',
    ],
    highlights: [
      'Processed and calculated uploaded client designs.',
      'Formed invoices for customized orders.',
      'Coordinated simultaneous module communication and performance fixes.',
    ],
    source: 'work',
  },
  {
    id: 'eatstreat',
    title: 'EatStreat',
    period: 'Binariks',
    domain: 'Delivery',
    summary:
      'iPad platform connecting restaurants with delivery services — receive, process, and track orders from placement to delivery, including AngularJS→Angular migration.',
    tech: [
      'Angular.js',
      'Angular',
      'RxJS',
      'Ionic',
      'AWS',
      'NgRx',
      'Protractor',
      'Jasmine',
    ],
    highlights: [
      'Ported legacy AngularJS features to modern Angular.',
      'Supported and extended restaurant order workflows.',
      'Estimated and planned delivery with the team.',
    ],
    source: 'work',
  },
  {
    id: 'wizdi',
    title: 'WIZDI',
    period: 'July 2026 – Present · Binariks',
    domain: 'Learning',
    summary:
      'Interactive learning platform empowering teachers and students (Israel): hybrid activities, tools, materials and traditional study methods; iframe integrations with external exercise platforms; roles and permissions for controlled access. Currently turn AI-generated client prototypes into production features.',
    tech: [
      'Angular',
      'TypeScript',
      'ASP.NET Core',
      'Entity Framework Core',
      '.NET',
      'SQL Server',
      'MongoDB',
      'Redis',
      'Node.js',
      'SOA',
      'xAPI',
      'LRS',
      'Cursor',
      'Claude Code',
    ],
    highlights: [
      'Currently turn AI-generated prototypes from a vibe-coding client into production features — structure, types, error handling, APIs, auth, roles and database.',
      'Bridge vibe-coded prototypes into a stable product for non-technical users; maintain a per-project LLM wiki.',
      'Hybrid learning UI with thousands of activities/tools/materials and iframe integrations from external platforms.',
      'Role-based access and permissions for controlled, efficient feature access.',
    ],
    source: 'work',
    featured: true,
  },
  {
    id: 'aleph',
    title: 'Aleph',
    period: 'Binariks',
    domain: 'Tooling',
    summary:
      'Military-tech tooling for artillery processes — preparation, shooting trajectory, group building, and group management.',
    tech: ['Angular', 'RxJS', 'Angular Material'],
    highlights: [
      'Designed and maintained trajectory and group-management features.',
      'Supported production reliability and bug fixing.',
    ],
    source: 'work',
  },
  {
    id: 'medvisit',
    title: 'Medvisit',
    period: 'Binariks',
    domain: 'Health',
    summary:
      'Digital healthcare platform for booking doctor visits, medical request forms, profiles, visit history, and care evaluation with multilingual responsive UI.',
    tech: ['Angular', 'Angular Material', 'Bootstrap', 'REST API'],
    highlights: [
      'Delivered patient flows for auth, visit requests, profile, and history.',
      'Built complex reactive forms with validation for medical requests.',
      'Improved UX with toasts, loaders, and validation states.',
    ],
    source: 'work',
  },
  {
    id: 'admin-tool',
    title: 'Administration Tool',
    period: 'Binariks',
    domain: 'Internal',
    summary:
      'Internal tool for managers and accountants to manage time reports, employee task time, calendar leave (vacation/sick), and workforce distribution across projects.',
    tech: [
      'Angular',
      'RxJS',
      'Angular Material',
      'ASP.NET Core',
      'Entity Framework Core',
      '.NET',
      'SQL Server',
    ],
    highlights: [
      'Implemented department-driven reporting and leave workflows.',
      'Resolved performance issues across modules.',
      'Collaborated closely with BAs and QAs.',
    ],
    source: 'work',
  },
]

export function orderedByIds(ids: string[]): Project[] {
  return ids
    .map((id) => projects.find((p) => p.id === id))
    .filter((p): p is Project => Boolean(p))
}

const WORK_ORDER = [
  'wizdi',
  'cardsnacks',
  'botsi',
  'ghouse',
  'maltzah',
  'eatstreat',
  'aleph',
  'medvisit',
  'admin-tool',
]

const PET_ORDER = [
  'grocery-cards',
  'anitube-personal',
  'ua-pricewatch',
  'club4catalog',
  'virtual-try-on',
  'money',
  'pc-checkers',
  'talenttrace',
  'kindergarten',
]

export function getWorkProjects(): Project[] {
  const ordered = orderedByIds(WORK_ORDER)
  const rest = projects.filter(
    (p) => p.source === 'work' && !WORK_ORDER.includes(p.id),
  )
  return [...ordered, ...rest]
}

export function getPetProjects(): Project[] {
  const ordered = orderedByIds(PET_ORDER)
  const rest = projects.filter(
    (p) => p.source === 'personal' && !PET_ORDER.includes(p.id),
  )
  return [...ordered, ...rest]
}

export function getProjectById(id: string): Project | undefined {
  return projects.find((p) => p.id === id)
}
