import type { SkillGroup } from './types'

export const skillGroups: SkillGroup[] = [
  {
    id: 'ai',
    title: 'AI & LLM',
    items: [
      'Gemini API',
      'Prompt engineering',
      'Structured JSON output',
      'Multimodal image generation',
      'Cursor',
      'Claude Code',
      'LLM wiki / agent context',
    ],
  },
  {
    id: 'frameworks',
    title: 'Frameworks',
    items: [
      'Angular',
      'React',
      'Next.js',
      'Ionic',
      'Node.js',
      'NestJS',
      'Fastify',
      'Express',
    ],
  },
  {
    id: 'ui',
    title: 'UI',
    items: [
      'HTML5',
      'CSS3',
      'SCSS/SASS/LESS',
      'Bootstrap',
      'Angular Material',
      'MUI',
    ],
  },
  {
    id: 'state',
    title: 'State & Reactive',
    items: ['RxJS', 'NgRx', 'Redux/RTK'],
  },
  {
    id: 'languages',
    title: 'Languages',
    items: ['TypeScript', 'JavaScript', 'Python (basic)', 'C# (basic)'],
  },
  {
    id: 'data',
    title: 'Data',
    items: [
      'PostgreSQL',
      'MongoDB',
      'MySQL',
      'SQL Server',
      'Redis',
      'ClickHouse',
      'Supabase',
      'Prisma',
      'TypeORM',
    ],
  },
  {
    id: 'delivery',
    title: 'Delivery',
    items: ['Docker', 'GitHub Actions', 'Azure DevOps', 'AWS', 'Git', 'CI/CD'],
  },
  {
    id: 'other',
    title: 'Other',
    items: [
      'WebSockets',
      'Web Workers',
      'Chart.js',
      'AmCharts',
      'Firebase',
      'JWT',
      'Medusa',
      'Shopify',
      'Stripe',
    ],
  },
]
