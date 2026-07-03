# AGENTS.md — Kitesplash Website Refactor

## Mission
Refactor kitesplash.com from a legacy Wix presentation into a fast, accessible, SEO-first, conversion-focused local website while preserving the existing domain authority, brand recognition, products, reviews, and local Fehmarn positioning.

## Working mode
- Inspect before editing.
- Plan changes that affect routing, SEO, content models, or more than three files.
- Keep implementation batches small and independently testable.
- Do not invent prices, certifications, review counts, availability, legal terms, or business claims.
- Mark unresolved business facts with `TODO(business-confirmation)`.
- Prefer explicit schemas and reusable data over duplicated copy.

## Recommended stack
Default implementation target:
- Next.js 15+ App Router
- TypeScript strict mode
- React Server Components by default
- Tailwind CSS or CSS Modules; do not mix styling systems without justification
- Zod for content/config validation
- Vitest for unit tests
- Playwright for smoke, responsive, and visual checks
- ESLint + Prettier
- Static-first deployment where possible

A plain static implementation is acceptable if the user explicitly chooses it. Do not introduce a CMS until content ownership and editing requirements justify one.

## Non-negotiable quality gates
- `strict: true`; no `any`, unsafe casts, or ignored TypeScript errors.
- Semantic HTML, keyboard navigation, visible focus states, WCAG AA contrast.
- Responsive at 360, 390, 768, 1024, 1440, and 1920 px.
- No horizontal overflow.
- Lighthouse targets on production-like builds: Performance >= 90, Accessibility >= 95, Best Practices >= 95, SEO >= 95.
- Correct canonical URLs, metadata, Open Graph, robots.txt, sitemap.xml, and structured data.
- Preserve or redirect every existing indexed Wix URL.
- Images must include meaningful alt text, dimensions, responsive sources, and modern formats.
- Never expose secrets or private contact-form credentials client-side.

## Content source of truth
Create typed data modules or validated content files for:
- products and prices
- course inclusions and prerequisites
- locations/spots
- FAQs
- testimonials
- contact information
- navigation

Never hard-code the same price in multiple page components. All price cards, comparison tables, JSON-LD offers, and CTA messages must consume the same product record.

## Product model
At minimum:
```ts
interface Product {
  id: string;
  slug: string;
  name: string;
  category: 'kite-course' | 'supervision' | 'rental' | 'sup' | 'voucher';
  audience: string[];
  summary: string;
  durationLabel: string;
  price: { amount: number; currency: 'EUR'; unit: string; qualifier?: string };
  groupSize?: { min: number; max: number };
  included: string[];
  prerequisites: string[];
  featured: boolean;
  active: boolean;
}
```
Validate data at build time.

## SEO rules
- One primary search intent per landing page.
- Avoid keyword stuffing and near-duplicate location phrases.
- Use German slugs without unnecessary stop words.
- Add breadcrumbs and `BreadcrumbList` JSON-LD.
- Use `LocalBusiness`/`SportsActivityLocation`, `Service`, `Offer`, and valid `FAQPage` markup where appropriate.
- Do not add self-serving review schema unless eligibility is verified.
- Keep NAP details identical across the site.
- Redirect old Wix URLs with permanent 301 redirects.
- Do not delete the old `/angebote` URL without a redirect or a currently valid replacement.

## Conversion rules
Every commercial page should contain:
- a clear audience/problem statement
- price and inclusions
- duration/group size
- weather and scheduling explanation
- trust proof
- a primary WhatsApp CTA
- an accessible fallback contact method

WhatsApp links should prefill structured context but must URL-encode the message.

## Visual rules
- Use authentic Kitesplash/Fehmarn imagery when available.
- Avoid generic tropical stock imagery that misrepresents Fehmarn.
- Keep the logo legible at small sizes; use a separate icon/favicon variant.
- Limit each theme to two primary colors and one accent.
- Avoid excessive carousels, parallax, auto-playing audio, and layout-shifting animations.
- Respect `prefers-reduced-motion`.

## Migration safety
Before launch:
1. Crawl/export all Wix URLs and metadata.
2. Create the redirect map.
3. Record baseline rankings, traffic, conversions, and Core Web Vitals.
4. Verify forms, analytics consent, Search Console, sitemap, robots, canonicals, and structured data.
5. Run link and asset checks.
6. Keep rollback instructions.

## Commands expected
Provide and maintain:
- `npm run dev`
- `npm run build`
- `npm run lint`
- `npm run typecheck`
- `npm run test`
- `npm run test:e2e`
- `npm run check`

## Completion report
For every implementation batch, report:
- files changed
- architecture decisions
- tests run and results
- screenshots produced
- remaining TODOs and business confirmations
- SEO or migration risks
