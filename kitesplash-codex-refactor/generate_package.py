from pathlib import Path
import textwrap, json
B=Path('/mnt/data/kitesplash-codex-refactor')

(B/'README.md').write_text('''# Kitesplash Wix Refactor – Codex Starter Pack

Dieses Paket enthält die Analyse, Zielarchitektur, SEO-Migration, Produktmodellierung, zehn Designrichtungen, lokale Mockups sowie eine projektspezifische `AGENTS.md` für die Umsetzung mit Codex.

## Schnellstart

1. Repository entpacken und mit Git initialisieren.
2. `AGENTS.md` und `docs/00-executive-summary.md` lesen.
3. Die Design-Screenshots unter `designs/screenshots/` vergleichen.
4. Eine Richtung auswählen oder die empfohlene Hybridrichtung verwenden.
5. `prompts/01-plan-refactor.md` in Codex Plan Mode ausführen.
6. Danach `prompts/02-implement-foundation.md` ausführen.

## Wichtiger Hinweis

Der lokale Browser der Erstellungsumgebung konnte `kitesplash.com` aufgrund einer Netzwerkisolation nicht direkt rendern. Daher enthält `current-site/` die öffentlich indexierte Bestandsaufnahme und eine Capture-Anleitung, aber keine als echt ausgegebenen Fullpage-Screenshots. Die Design-Mockups sind dagegen vollständig lokal reproduzierbar.
''',encoding='utf-8')

(B/'AGENTS.md').write_text('''# AGENTS.md — Kitesplash Website Refactor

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
''',encoding='utf-8')

docs={
'00-executive-summary.md':'''# Executive Summary

Kitesplash has a commercially useful offer set, strong local relevance, a memorable name, and valuable trust signals. The current Wix site underperforms because the same products and prices are repeated inconsistently, the navigation lacks a clear hierarchy, old campaign content remains public, and most commercial pages do not have focused search intent or a guided booking path.

## Recommended direction
Use a hybrid of:
- Nordic Ocean Minimal for structure and trust
- Caribbean Fehmarn for warmth
- Fehmarn Local for organic search
- Booking First for conversion
- Friendly Surf School for beginner accessibility

## First release objective
A fast static-first site with typed product data, dedicated course pages, local landing pages, a structured WhatsApp inquiry flow, redirect parity with Wix URLs, and measurable SEO/conversion baselines.
''',
'01-current-site-audit.md':'''# Current Website Audit

## Publicly discoverable pages
- `/`
- `/preise`
- `/kurse`
- `/angebote`
- `/gutscheine`
- `/bewertungen`
- `/faq`
- `/kontakt`
- `/galerie`
- legal pages and additional menu items

## High-impact issues
1. Price conflicts: private lessons appear as 90 or 95 EUR; supervised kiting appears as 30 or 33 EUR/hour.
2. Duplicate product descriptions across home and price pages.
3. An expired July/August 2024 campaign remains public.
4. Typographical errors reduce trust: “Kitepots”, “Kitekursurs”, “Vorraussetzung”, and others.
5. Navigation mixes commercial, informational, gallery, and legal pages at the same level.
6. Gallery pages carry little indexable context.
7. Generic image labels suggest weak image SEO.
8. The booking journey relies heavily on generic phone/WhatsApp contact without enough context.
9. Benefits such as small groups, included equipment, mobile spot choice, and language support are not consistently prioritized.
10. Footer copyright text appears stale.

## Existing strengths
- Strong exact local relevance around Fehmarn and Wallnau.
- A clear phone/WhatsApp channel.
- Broad product range: beginner, advanced, private, kids, supervised kiting, rental, SUP, vouchers.
- Positive testimonials emphasizing patience, equipment, competence, and location.
- Tourism/camping citations and VDWS-license mention on the camping partner page.
''',
'02-information-architecture.md':'''# Target Information Architecture

```
/
/kitesurfkurse/
/kitesurfkurse/schnupperkurs-fehmarn/
/kitesurfkurse/anfaengerkurs-fehmarn/
/kitesurfkurse/aufsteigerkurs-fehmarn/
/kitesurfkurse/privatunterricht-fehmarn/
/kitesurfkurse/kids-familienkurs-fehmarn/
/kitesurfkurse/betreutes-kiten-fehmarn/
/kite-materialverleih-fehmarn/
/sup-fehmarn/
/sup-fehmarn/verleih/
/sup-fehmarn/anfaengerkurs/
/sup-fehmarn/sunset-tour/
/preise/
/kitespots-fehmarn/
/kitespots-fehmarn/wallnau/
/kitespots-fehmarn/gold/
/kitespots-fehmarn/gollendorf/
/kitespots-fehmarn/gruener-brink/
/kitespots-fehmarn/orth/
/ueber-uns/
/bewertungen/
/gutscheine/
/faq/
/kontakt/
```

## Header
Kurse · Verleih · Preise · Fehmarn & Spots · Über uns · FAQ · **Jetzt anfragen**

## Footer
Kontakt · Bewertungen · Gutscheine · Galerie · Jobs · Impressum · Datenschutz
''',
'03-products-and-pricing.md':'''# Product and Pricing Inventory

All values below are extracted from publicly indexed site copy and must be confirmed before publishing.

| Product | Publicly stated price | Status |
|---|---:|---|
| Schnupperkurs | 129 EUR | confirm scope and participant count |
| Anfänger/Fortgeschritten | 299 EUR p.P. | split into clearer products |
| Privatstunde | 90/95 EUR | conflict; confirm |
| Privatgruppe | 110 EUR/h | confirm participants |
| Kidskurs mit Eltern | 345 EUR | confirm scope |
| Betreutes Kiten, own material | 30/33 EUR/h | conflict; confirm |
| Betreutes Kiten, with material | 110 EUR / 3h | confirm |
| Safety module | 60 EUR | confirm |
| Kite set rental | 90 EUR / 3h; 120 EUR/day | confirm |
| SUP rental | 10 EUR/h; 50 EUR/day | confirm |
| SUP beginner course | 30 EUR | confirm |
| SUP private lesson | 50 EUR | confirm |
| SUP sunset tour | 35 EUR | confirm duration/inclusions |

## Required decision
Do not begin final copy or JSON-LD offers until the business owner approves a single canonical price sheet.
''',
'04-seo-strategy.md':'''# SEO Strategy

## Primary clusters
- Kiteschule Fehmarn
- Kitesurfen lernen Fehmarn
- Kitekurs Fehmarn Anfänger
- Kitesurf Privatunterricht Fehmarn
- Kitekurs Kinder Fehmarn
- Kitematerial Verleih Fehmarn
- SUP Verleih Fehmarn / Wallnau
- Kitespots Fehmarn by wind direction

## Technical work
- Export all indexed Wix URLs and create a 301 redirect map.
- Generate canonical metadata, sitemap.xml, robots.txt, OG/Twitter metadata.
- Add typed JSON-LD generators.
- Use responsive WebP/AVIF assets and meaningful alt text.
- Improve internal linking between courses, spots, prices, FAQ, camping, and contact.
- Add breadcrumbs.
- Remove or update the expired 2024 promotion.
- Verify NAP consistency.

## Content principles
- One search intent per page.
- Natural German; no repeated “Kiteschule [spot] Fehmarn” constructions.
- Answer real booking objections: wind, cancellation, duration, transport, equipment, minimum age, prior experience, and accommodation.
''',
'05-migration-plan.md':'''# Wix-to-Local Migration Plan

## Phase 0 — Baseline
Export URLs, titles, descriptions, headings, image references, analytics, Search Console queries, backlinks, conversions, and Core Web Vitals.

## Phase 1 — Foundation
Create typed content models, design tokens, navigation, page shell, metadata helpers, structured-data helpers, and test infrastructure.

## Phase 2 — Commercial pages
Implement home, prices, course index, course details, rental, SUP, voucher, and contact.

## Phase 3 — Local SEO
Implement Fehmarn/spot pages, camping integration, location schema, breadcrumbs, and contextual internal links.

## Phase 4 — Trust and media
Add verified testimonials, instructor profiles, safety/qualification details, optimized gallery, and authentic imagery.

## Phase 5 — Migration validation
Run crawl comparison, redirects, visual tests, form tests, accessibility tests, Lighthouse, schema validation, and analytics consent checks.

## Phase 6 — Launch
Deploy behind preview URL, verify with stakeholders, switch DNS/domain, submit sitemap, monitor 404s/rankings/conversions, retain rollback path.
''',
'06-design-system.md':'''# Recommended Design System

## Palette
- Deep Ocean `#073B4C`
- Kite Blue `#118AB2`
- Aqua `#36C9C6`
- Sun Yellow `#FFD166`
- Coral `#EF476F`
- Sand `#F7F1E3`

Use only two primary colors plus one accent per page theme.

## Typography
Recommended default: Manrope for headings and Inter for body copy. Self-host only properly licensed files or use system fallbacks.

## Components
- Header + mobile navigation
- Hero with two CTAs and trust strip
- Product card and product comparison
- Course finder
- Testimonial card
- Spot card/map
- Included-services checklist
- Weather/scheduling explanation
- FAQ accordion
- WhatsApp inquiry composer
- Footer with NAP and legal links
''',
'07-analytics-and-conversion.md':'''# Analytics and Conversion Plan

Track meaningful events rather than raw clicks:
- `course_view`
- `course_compare`
- `course_finder_complete`
- `whatsapp_inquiry_start`
- `whatsapp_inquiry_submit`
- `phone_click`
- `contact_form_submit`
- `voucher_inquiry`
- `rental_inquiry`

Capture product slug, page type, participant count, experience level, and requested period where consent and privacy rules permit it. Do not send message contents or personal information to analytics.
''',
'08-content-checklist.md':'''# Business Confirmation Checklist

- Canonical 2026 price list
- Exact durations and group sizes
- Minimum ages and swimming prerequisites
- Weather cancellation/rescheduling rules
- Refund and voucher validity rules
- Accepted payment methods
- Instructor names, qualifications, licenses, and years of experience
- Insurance and safety statements
- Equipment brands currently used
- Season dates and opening hours
- Current Google rating and review count
- Correct NAP details
- Supported teaching languages
- Whether pickup/transport is offered
- Image usage rights and participant releases
''',
'09-redirect-map.csv':'''old_path,new_path,status,notes
/,/,301,retain homepage
/preise,/preise/,301,
/kurse,/kitesurfkurse/,301,
/angebote,/,301,replace expired campaign or redirect to current offer
/gutscheine,/gutscheine/,301,
/bewertungen,/bewertungen/,301,
/faq,/faq/,301,
/kontakt,/kontakt/,301,
/galerie,/galerie/,301,
''',
'10-screenshot-capture.md':'''# Capture the Existing Wix Site

Run this on a machine with normal internet access:

```bash
python -m venv .venv
source .venv/bin/activate
pip install playwright
playwright install chromium
python current-site/capture_site.py
```

The script captures desktop and mobile full-page screenshots and extracts page metadata. Review cookie banners and dynamic elements before treating captures as the final baseline.
'''
}
for n,c in docs.items(): (B/'docs'/n).write_text(c,encoding='utf-8')

(B/'current-site/README.md').write_text('''# Current Site Baseline

The environment that created this package could search and inspect public indexed content but could not resolve the live Wix host from its local browser. No fabricated live screenshots are included. Run `capture_site.py` in a normal network environment to populate the screenshot folders.
''',encoding='utf-8')

(B/'prompts/01-plan-refactor.md').write_text('''# Codex Prompt — Plan the Kitesplash Refactor

Read `AGENTS.md` and every document under `docs/`. Inspect the repository before proposing changes.

Create a detailed implementation plan under `docs/plans/kitesplash-refactor/` split into independently executable tasks. The plan must cover:
- target framework and repository structure
- typed product/content models
- design tokens and component architecture
- all target routes and old-Wix redirects
- SEO metadata and structured-data architecture
- image pipeline
- accessibility
- contact and WhatsApp conversion flow
- analytics events and consent
- testing and visual regression
- migration, launch, monitoring, and rollback

Do not implement application code in this run. Do not invent business facts. Add a decision log and a list of `TODO(business-confirmation)` items. For each task include dependencies, files expected to change, acceptance criteria, tests, risks, and recommended model strength.
''',encoding='utf-8')
(B/'prompts/02-implement-foundation.md').write_text('''# Codex Prompt — Implement Foundation

Read `AGENTS.md`, the approved design direction, and the generated plan. Implement only the foundation batch:
- project scaffolding
- strict TypeScript and quality scripts
- design tokens
- global layout, header, mobile navigation, and footer
- typed navigation/contact/site configuration
- typed product schema with build-time validation
- metadata, sitemap, robots, canonical, and JSON-LD helpers
- baseline unit and Playwright tests

Do not implement all pages yet. Use local placeholder assets with explicit TODO markers where authentic assets are unavailable. Run all quality checks and include desktop/mobile screenshots in the completion report.
''',encoding='utf-8')
(B/'prompts/03-implement-commercial-pages.md').write_text('''# Codex Prompt — Implement Commercial Pages

Implement the homepage, course overview, course detail template, prices, rental, SUP, vouchers, and contact flows using the canonical typed product data. Follow `AGENTS.md`. Ensure every page has focused metadata, internal links, trust proof, and structured WhatsApp CTAs. Do not duplicate price strings in components. Add responsive and accessibility tests and produce screenshots at 390px and 1440px.
''',encoding='utf-8')

styles=[
('01-nordic-ocean','Nordic Ocean Minimal','#073B4C','#F7FAFC','#FFD166','Clean, ruhig und vertrauenswürdig'),
('02-caribbean-fehmarn','Caribbean Fehmarn','#087E8B','#FFF5E1','#FF5A5F','Urlaub, Wärme und Leichtigkeit'),
('03-action-performance','Action Performance','#101820','#F3F5F7','#B7F000','Dynamisch, technisch und sportlich'),
('04-friendly-surf-school','Friendly Surf School','#275DAD','#FFF8EF','#FFB703','Nahbar, weich und anfängerfreundlich'),
('05-fehmarn-local','Fehmarn Local','#12355B','#F7F3E8','#D1495B','Regional, authentisch und norddeutsch'),
('06-premium-coaching','Premium Coaching','#123C3A','#F4EFE4','#D4A72C','Exklusiv und auf Privatkunden fokussiert'),
('07-kitesplash-club','Kitesplash Club','#342E37','#F8F7FF','#2EC4B6','Community und langfristige Bindung'),
('08-booking-first','Booking First','#0B3954','#FFFFFF','#FFB400','Maximal klar und conversion-orientiert'),
('09-editorial-adventure','Editorial Adventure','#202A25','#F2E9DC','#E85D04','Storytelling und Content-Marketing'),
('10-bold-pop-splash','Bold Pop Splash','#3A0CA3','#FFF4FC','#F72585','Laut, jung und unverwechselbar')]

hero_svg='''<svg viewBox="0 0 900 560" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="900" height="560" rx="42" fill="url(#g)"/><circle cx="690" cy="150" r="74" fill="rgba(255,255,255,.25)"/><path d="M0 370 Q180 300 360 380 T900 350 V560 H0Z" fill="rgba(255,255,255,.38)"/><path d="M0 430 Q170 350 350 440 T900 410 V560 H0Z" fill="rgba(255,255,255,.55)"/><path d="M520 85 Q690 60 780 240 Q620 220 520 85Z" fill="white" opacity=".92"/><path d="M650 210 L590 380" stroke="white" stroke-width="5"/><circle cx="580" cy="390" r="22" fill="white"/><path d="M550 420 Q620 400 680 425" fill="none" stroke="white" stroke-width="10" stroke-linecap="round"/></svg>'''

for slug,title,primary,bg,accent,tagline in styles:
  svg=hero_svg%(primary,accent)
  html=f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>
  *{{box-sizing:border-box}} body{{margin:0;background:{bg};color:{primary};font-family:Inter,Arial,sans-serif}} .wrap{{max-width:1220px;margin:auto;padding:0 28px}} header{{height:82px;display:flex;align-items:center;justify-content:space-between}} .logo{{font-size:28px;font-weight:900;letter-spacing:-1px}} nav{{display:flex;gap:26px;align-items:center;font-weight:700}} .btn{{background:{accent};color:#111;padding:14px 22px;border-radius:999px;text-decoration:none;font-weight:900;display:inline-block}} .hero{{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center;padding:58px 0 70px}} .eyebrow{{text-transform:uppercase;letter-spacing:.18em;font-size:13px;font-weight:900}} h1{{font-size:68px;line-height:.98;letter-spacing:-3px;margin:18px 0}} .lead{{font-size:20px;line-height:1.55;max-width:650px}} .actions{{display:flex;gap:14px;margin:28px 0}} .ghost{{border:2px solid {primary};padding:12px 20px;border-radius:999px;font-weight:900}} .visual svg{{width:100%;filter:drop-shadow(0 24px 35px rgba(0,0,0,.14))}} .trust{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:70px}} .trust div,.card{{background:rgba(255,255,255,.72);padding:20px;border-radius:22px;box-shadow:0 10px 30px rgba(0,0,0,.06)}} section{{padding:68px 0}} h2{{font-size:42px;letter-spacing:-1.5px;margin:0 0 10px}} .cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:28px}} .card h3{{font-size:24px;margin:8px 0}} .price{{font-size:30px;font-weight:900;color:{accent}}} .steps{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}} .num{{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:{accent};color:#111;font-weight:900}} footer{{padding:48px 0;border-top:1px solid rgba(0,0,0,.15)}}
  @media(max-width:700px){{.wrap{{padding:0 18px}} header{{height:68px}} nav a:not(.btn){{display:none}} .logo{{font-size:23px}} .hero{{grid-template-columns:1fr;padding:36px 0}} h1{{font-size:46px;letter-spacing:-2px}} .lead{{font-size:17px}} .visual{{order:-1}} .trust,.cards,.steps{{grid-template-columns:1fr}} h2{{font-size:34px}} section{{padding:44px 0}}}}
  </style></head><body><div class="wrap"><header><div class="logo">KITESPLASH</div><nav><a>Kurse</a><a>Verleih</a><a>Preise</a><a>Fehmarn</a><a class="btn">Jetzt anfragen</a></nav></header><main><div class="hero"><div><div class="eyebrow">{title}</div><h1>Kitesurfen lernen auf Fehmarn.</h1><p class="lead">Persönliche Kitekurse für Anfänger, Aufsteiger und Familien. Kleine Gruppen, komplettes Material und der passende Spot für den Wind.</p><div class="actions"><a class="btn">Kurs auswählen</a><span class="ghost">WhatsApp</span></div><p><strong>{tagline}</strong></p></div><div class="visual">{svg}</div></div><div class="trust"><div>✓ Kleine Gruppen</div><div>✓ Material inklusive</div><div>✓ Direkt in Wallnau</div><div>✓ DE · EN · ES</div></div><section><div class="eyebrow">Unsere beliebtesten Angebote</div><h2>Der richtige Kurs für deinen nächsten Schritt</h2><div class="cards"><article class="card"><small>ERSTER EINSTIEG</small><h3>Schnupperkurs</h3><p>Lerne Kite, Windfenster und Sicherheit in einer persönlichen Session kennen.</p><div class="price">129 €</div></article><article class="card"><small>BESTSELLER</small><h3>Anfängerkurs</h3><p>Vom sicheren Handling bis zu deinen ersten kontrollierten Metern auf dem Board.</p><div class="price">299 €</div></article><article class="card"><small>MAXIMAL PERSÖNLICH</small><h3>Privatcoaching</h3><p>Individuelle Ziele, direktes Feedback und maximale Zeit mit deinem Coach.</p><div class="price">ab 95 €</div></article></div></section><section><div class="eyebrow">So funktioniert es</div><h2>Einfach anfragen. Wind prüfen. Loslegen.</h2><div class="steps"><div class="card"><div class="num">1</div><h3>Kurs wählen</h3><p>Finde das passende Level.</p></div><div class="card"><div class="num">2</div><h3>Zeitraum senden</h3><p>Per WhatsApp oder Formular.</p></div><div class="card"><div class="num">3</div><h3>Wind abstimmen</h3><p>Wir wählen Zeit und Spot.</p></div><div class="card"><div class="num">4</div><h3>Ab aufs Wasser</h3><p>Material ist vorbereitet.</p></div></div></section></main><footer><strong>Kitesplash Fehmarn</strong> · Strandcamping Wallnau · Platz K141 · 0174 4043579</footer></div></body></html>'''
  (B/'designs/html'/f'{slug}.html').write_text(html,encoding='utf-8')

(B/'designs/README.md').write_text('''# Design Concepts

Each concept is supplied as editable standalone HTML and as desktop/mobile screenshots. Content and prices in mockups are illustrative representations of public website copy and still require business confirmation.

Recommended hybrid: 01 structure + 02 warmth + 05 local content + 08 booking flow + 04 approachable components.
''',encoding='utf-8')

(B/'src/README.md').write_text('Application implementation starts here after the planning task. The current package intentionally contains no assumed framework scaffold.\n',encoding='utf-8')
(B/'public/README.md').write_text('Place verified, licensed Kitesplash assets here. Preserve originals outside the optimized build outputs.\n',encoding='utf-8')
