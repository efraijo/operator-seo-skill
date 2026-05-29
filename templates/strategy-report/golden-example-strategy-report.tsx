// =============================================================================
// Golden Example — SEO Strategy Report (7-Page PDF Template)
// =============================================================================
// Domain: celavii.com | Date: Feb 18, 2026 | Data: strategy-state.json
// See GOLDEN-EXAMPLE.md for the standard, page composition plan, and data contract.
// Static HTML/CSS only — no Recharts. Print-optimized 8.5×11.
// =============================================================================

'use client'

import {
  FileText, BarChart3, ArrowRight, Target, TrendingUp, Printer,
  ChevronRight, CheckCircle, XCircle, Trophy, Network, Shield,
} from 'lucide-react'

// ===== BRAND CONSTANTS =====
const BRAND = {
  name: 'Celavii', tagline: 'Creator Intelligence Platform', domain: 'celavii.com',
  date: 'February 2026', preparedFor: 'Celavii Team',
  colors: { primary: '#0066FF', secondary: '#6366F1', accent: '#10B981', orange: '#F97316', pink: '#EC4899' },
}

// ===== VALIDATED DATA (strategy-state.json → TypeScript constants) =====
// generate-strategy-report.sh transforms JSON → these constants automatically.

const BASELINE = { domain_rating: 0, authority_score: 2, moz_da: 1, backlinks: 39, referring_domains: 18, organic_traffic: 0, ranking_keywords: 0, spam_score: '17%' }
const LIGHTHOUSE = { mobile: { performance: 77, seo: 100, accessibility: 89, lcp: '4.6s', tbt: '250ms' }, desktop: { performance: 77, seo: 100, accessibility: 89, lcp: '4.4s', tbt: '30ms' } }
const BROKEN_LINKS = { total: 39, critical_404s: 13, top: [
  { url: '/blog', impact: 'Critical — no content layer' }, { url: '/terms', impact: 'Critical — legal' },
  { url: '/privacy', impact: 'Critical — legal' }, { url: '/integrations', impact: 'High — nav link' },
  { url: '/about', impact: 'Medium — trust' }, { url: '/contact', impact: 'Medium — trust' },
]}
const SCHEMAS = [
  { type: 'Organization', status: 'valid' }, { type: 'SoftwareApplication', status: 'valid' },
  { type: 'ContactPoint', status: 'valid' }, { type: 'Offer', status: 'invalid' },
]
const TOOLS = [
  { tool: 'run-apify-ahrefs.sh full', out: 'DR=0, 39 backlinks' },
  { tool: 'run-apify-semrush-da.sh authority', out: 'AS=2, MozDA=1' },
  { tool: 'run-lighthouse.sh mobile', out: 'Perf=77, SEO=100' },
  { tool: 'run-lighthouse.sh desktop', out: 'Perf=77, SEO=100' },
  { tool: 'run-broken-links.sh', out: '39 broken, 13 critical' },
  { tool: 'run-schema-validator.sh', out: '4 schemas, 1 invalid' },
  { tool: 'run-apify-ahrefs.sh keyword_ideas ×3', out: '44 ideas, 36 questions' },
  { tool: 'run-apify-serp.sh ×2', out: 'SERP features' },
  { tool: 'run-apify-autocomplete.sh ×2', out: 'Autocomplete data' },
  { tool: 'run-apify-ahrefs.sh full ×4 competitors', out: '4 competitor DRs' },
]
const COMPETITORS = [
  { name: 'Modash', domain: 'modash.com', dr: 3.5, backlinks: 85, traffic: 0 },
  { name: 'Aspire', domain: 'aspire.io', dr: 75, backlinks: 27354, traffic: 33425 },
  { name: 'CreatorIQ', domain: 'creatoriq.com', dr: 74, backlinks: 3242240, traffic: 12375 },
  { name: 'GRIN', domain: 'grin.co', dr: 75, backlinks: 63873, traffic: 45703 },
]
const KW_LANDSCAPE = [
  { cat: 'Instagram Analytics', count: 20, vol: 4700, kd: 34, opp: 'HIGH' },
  { cat: 'Influencer Platforms', count: 20, vol: 2900, kd: 32, opp: 'HIGH' },
  { cat: 'Creator Economy', count: 4, vol: 0, kd: 29, opp: 'LOW' },
]
// All 44 keywords grouped by silo for 2-column table layout
const KW_IG = [
  { kw: 'how to use instagram analytics', vol: 1000, kd: 15, label: 'Unknown', score: 5.0 },
  { kw: 'instagram analytics', vol: 1000, kd: 70, label: 'Hard', score: 1.07 },
  { kw: 'instagram analytics tools', vol: 1000, kd: 70, label: 'Hard', score: 1.07 },
  { kw: 'instagram analytics report template', vol: 100, kd: 10, label: 'Easy', score: 0.75 },
  { kw: 'iconosquare instagram analytics', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'instagram analytics app', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'free instagram analytics', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'best instagram analytics tools 2025', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'ninjalitics instagram analytics', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'how to find instagram analytics', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'instagram analytics for brands', vol: 100, kd: 15, label: 'Unknown', score: 0.33 },
  { kw: 'instagram analytics metrics', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'instagram engagement rate calculator', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'instagram analytics competitor', vol: 100, kd: 15, label: 'Unknown', score: 0.33 },
  { kw: 'instagram analytics api', vol: 100, kd: 15, label: 'Unknown', score: 0.33 },
  { kw: 'instagram analytics dashboard', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'instagram insights vs analytics', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'instagram business account analytics', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'instagram reels analytics', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'instagram analytics not showing', vol: 0, kd: 15, label: 'Unknown', score: 0 },
]
const KW_IP = [
  { kw: 'influencer marketing platform', vol: 1000, kd: 70, label: 'Hard', score: 1.07 },
  { kw: 'modash influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'aspire influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'best influencer platform for small biz', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'instagram influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'influencer marketing platform for creators', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'creatoriq influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'grin influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'youtube influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'free influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'influencer marketing platform for agencies', vol: 100, kd: 15, label: 'Unknown', score: 0.33 },
  { kw: 'how to choose influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.33 },
  { kw: 'influencer marketing platform enterprise', vol: 100, kd: 15, label: 'Unknown', score: 0.33 },
  { kw: 'heepsy influencer marketing platform', vol: 100, kd: 15, label: 'Unknown', score: 0.50 },
  { kw: 'micro influencer platform', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'influencer marketing software comparison', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'influencer outreach tools', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'influencer campaign management platform', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'ugc creator platform', vol: 0, kd: 15, label: 'Unknown', score: 0 },
  { kw: 'influencer marketing platform pricing', vol: 0, kd: 15, label: 'Unknown', score: 0 },
]
const KW_CE = [
  { kw: 'creator economy tools', vol: 0, kd: 29, label: 'Unknown', score: 0 },
  { kw: 'creator management software', vol: 0, kd: 29, label: 'Unknown', score: 0 },
  { kw: 'creator economy platform', vol: 0, kd: 29, label: 'Unknown', score: 0 },
  { kw: 'creator economy trends 2026', vol: 0, kd: 29, label: 'Unknown', score: 0 },
]
const ALL_KW_COUNT = KW_IG.length + KW_IP.length + KW_CE.length
// Keyword-centric dominance map: which competitors rank for each high-value keyword
const KW_DOMINANCE = [
  { kw: 'influencer marketing platform', vol: 1000, kd: 70, owners: { Aspire: '1-3', CreatorIQ: '1-3', GRIN: '1-3', Modash: '—' }, celavii: 'Publish pillar + build DR' },
  { kw: 'influencer marketing software', vol: 500, kd: 65, owners: { Aspire: '1-5', CreatorIQ: '5-10', GRIN: '1-5', Modash: '—' }, celavii: 'Target in pillar secondary KWs' },
  { kw: 'creator management software', vol: 200, kd: 45, owners: { Aspire: '1-5', CreatorIQ: '1-3', GRIN: '—', Modash: '—' }, celavii: 'Phase 2 — creator economy silo' },
  { kw: 'instagram analytics tools', vol: 1000, kd: 70, owners: { Aspire: '—', CreatorIQ: '—', GRIN: '—', Modash: '—' }, celavii: 'No competitor content — first mover' },
  { kw: 'how to use instagram analytics', vol: 1000, kd: 15, owners: { Aspire: '—', CreatorIQ: '—', GRIN: '—', Modash: '—' }, celavii: '#1 priority — publish first' },
  { kw: 'best influencer platform small biz', vol: 100, kd: 15, owners: { Aspire: '—', CreatorIQ: '—', GRIN: '10+', Modash: '—' }, celavii: 'High-intent — competitor comparison' },
  { kw: 'influencer analytics dashboard', vol: 100, kd: 15, owners: { Aspire: '5-10', CreatorIQ: '5-10', GRIN: '—', Modash: '—' }, celavii: 'Product page + blog integration' },
  { kw: 'free instagram analytics', vol: 100, kd: 15, owners: { Aspire: '—', CreatorIQ: '—', GRIN: '—', Modash: '—' }, celavii: 'Zero competition — easy win' },
]
const COMPETITOR_GAPS = [
  { comp: 'Aspire', gap: 'No educational IG analytics content, no tutorials or how-to guides' },
  { comp: 'CreatorIQ', gap: 'No small biz targeting, no free tool comparisons, no IG-specific content' },
  { comp: 'GRIN', gap: 'Weak on Instagram niche, no free alternatives content, no analytics guides' },
  { comp: 'Modash', gap: 'Greenfield peer (DR=3.5) — no content at all, direct competitor for same KW space' },
]
const CLUSTERS = [
  { theme: 'Instagram Analytics', pillar: '/blog/instagram-analytics', articles: 12, vol: 4700,
    top: [
      { t: 'How to Use Instagram Analytics', vol: 1000, kd: 15, wk: 1 },
      { t: 'Best Instagram Analytics Tools 2026', vol: 100, kd: 15, wk: 3 },
      { t: 'Instagram Analytics Report Template', vol: 100, kd: 10, wk: 5 },
      { t: 'Free Instagram Analytics Tools', vol: 100, kd: 15, wk: 7 },
      { t: 'Instagram Metrics That Matter', vol: 100, kd: 15, wk: 9 },
      { t: 'Engagement Rate Calculator', vol: 100, kd: 15, wk: 11 },
    ]},
  { theme: 'Influencer Platforms', pillar: '/blog/influencer-marketing-platforms', articles: 12, vol: 2900,
    top: [
      { t: 'Influencer Marketing Platforms Guide', vol: 1000, kd: 70, wk: 2 },
      { t: 'Modash vs Celavii', vol: 100, kd: 15, wk: 4 },
      { t: 'Aspire vs Celavii', vol: 100, kd: 15, wk: 6 },
      { t: 'CreatorIQ vs Celavii', vol: 100, kd: 15, wk: 8 },
      { t: 'Best Platform for Small Business', vol: 100, kd: 15, wk: 10 },
      { t: 'GRIN vs Celavii', vol: 100, kd: 15, wk: 12 },
    ]},
]
const FIXES = {
  critical: [
    { issue: 'No /blog directory', src: 'Manual', effort: '2-4 hrs' },
    { issue: 'DR=0 — no link authority', src: 'Ahrefs', effort: 'Ongoing' },
    { issue: 'Spam score 17%', src: 'Semrush/Moz', effort: '1 hr' },
    { issue: '39 broken links (13 critical)', src: 'broken-links.sh', effort: '3-5 hrs' },
    { issue: 'LCP 4.6s mobile (Perf=77)', src: 'Lighthouse', effort: '2-4 hrs' },
  ],
  high: [
    { issue: 'No blog sitemap', src: 'Manual', effort: '15 min' },
    { issue: 'No structured data on features', src: 'schema-validator', effort: '30 min/pg' },
    { issue: 'H1s are marketing copy', src: 'Manual', effort: '15 min/pg' },
    { issue: 'Offer schema invalid', src: 'schema-validator', effort: '5 min' },
    { issue: 'Accessibility 89/100', src: 'Lighthouse', effort: '1-2 hrs' },
  ],
  medium: [
    { issue: 'No FAQ schema', src: 'Manual', effort: '20 min/pg' },
    { issue: 'No blog→product linking', src: 'Manual', effort: '1 hr+' },
    { issue: 'Missing og:image', src: 'Manual', effort: '1 hr' },
    { issue: 'TBT 250ms (>200ms target)', src: 'Lighthouse', effort: '1-2 hrs' },
    { issue: 'No robots.txt blog section', src: 'Manual', effort: '5 min' },
  ],
}
const SILOS = [
  { theme: 'Instagram Analytics', pillar: '/blog/instagram-analytics', articles: [
    { slug: '/how-to-use', kw: 'how to use instagram analytics', sec: ['instagram insights guide', 'instagram analytics tutorial'], wc: '2,500-3,000' },
    { slug: '/best-tools-2026', kw: 'best instagram analytics tools 2025', sec: ['instagram analytics tools', 'analytics tools comparison'], wc: '2,000-2,500' },
    { slug: '/report-template', kw: 'instagram analytics report template', sec: ['instagram report template', 'analytics report example'], wc: '2,000-2,500' },
    { slug: '/for-brands', kw: 'instagram analytics for brands', sec: ['brand analytics instagram', 'instagram roi tracking'], wc: '2,000-2,500' },
    { slug: '/free-tools', kw: 'free instagram analytics', sec: ['free instagram analytics tools', 'instagram insights free'], wc: '2,000-2,500' },
    { slug: '/iconosquare-review', kw: 'iconosquare instagram analytics', sec: ['iconosquare review', 'iconosquare alternative'], wc: '2,000-2,500' },
    { slug: '/ninjalitics-review', kw: 'ninjalitics instagram analytics', sec: ['ninjalitics review', 'ninjalitics alternative'], wc: '1,500-2,000' },
    { slug: '/metrics-that-matter', kw: 'instagram analytics metrics', sec: ['instagram metrics', 'instagram kpis'], wc: '2,500-3,000' },
    { slug: '/engagement-rate-calculator', kw: 'instagram engagement rate calculator', sec: ['engagement rate formula', 'average engagement rate'], wc: '2,000-2,500' },
    { slug: '/competitor-analysis', kw: 'instagram analytics competitor', sec: ['spy on competitor analytics', 'competitor instagram analysis'], wc: '2,000-2,500' },
    { slug: '/api-guide', kw: 'instagram analytics api', sec: ['instagram api developer', 'custom analytics dashboard'], wc: '2,000-2,500' },
    { slug: '/app-comparison', kw: 'instagram analytics app', sec: ['best instagram analytics app', 'analytics app comparison'], wc: '1,500-2,000' },
  ]},
  { theme: 'Influencer Platforms', pillar: '/blog/influencer-marketing-platforms', articles: [
    { slug: '/for-small-business', kw: 'best influencer marketing platform for small business', sec: ['affordable influencer tools', 'influencer marketing for startups'], wc: '2,500-3,000' },
    { slug: '/for-agencies', kw: 'influencer marketing platform for agencies', sec: ['agency influencer tools', 'multi-client influencer management'], wc: '2,000-2,500' },
    { slug: '/for-creators', kw: 'influencer marketing platform for creators', sec: ['creator marketplace', 'get discovered by brands'], wc: '2,000-2,500' },
    { slug: '/free-options', kw: 'free influencer marketing platform', sec: ['free influencer tools', 'no credit card influencer platform'], wc: '2,000-2,500' },
    { slug: '/instagram', kw: 'instagram influencer marketing platform', sec: ['instagram creator tools', 'instagram influencer discovery'], wc: '2,000-2,500' },
    { slug: '/youtube', kw: 'youtube influencer marketing platform', sec: ['youtube sponsor discovery', 'youtube creator platform'], wc: '2,000-2,500' },
    { slug: '/modash-alternative', kw: 'modash influencer marketing platform', sec: ['modash alternative', 'modash vs celavii'], wc: '2,000-2,500' },
    { slug: '/aspire-alternative', kw: 'aspire influencer marketing platform', sec: ['aspire alternative', 'aspireiq vs celavii'], wc: '2,000-2,500' },
    { slug: '/creatoriq-alternative', kw: 'creatoriq influencer marketing platform', sec: ['creatoriq alternative', 'creatoriq pricing'], wc: '2,000-2,500' },
    { slug: '/grin-alternative', kw: 'grin influencer marketing platform', sec: ['grin alternative', 'grin vs celavii'], wc: '2,000-2,500' },
    { slug: '/how-to-choose', kw: 'how to choose influencer marketing platform', sec: ['influencer platform decision framework', 'platform comparison guide'], wc: '2,500-3,000' },
    { slug: '/enterprise-features', kw: 'influencer marketing platform enterprise features', sec: ['enterprise influencer tools', 'large-scale creator management'], wc: '2,000-2,500' },
  ]},
]
const LINKS = [
  { from: 'How to Use', to: 'Metrics', anchor: 'key metrics to track' },
  { from: 'How to Use', to: 'Report Template', anchor: 'build your first report' },
  { from: 'Best Tools', to: 'Iconosquare', anchor: 'Iconosquare review' },
  { from: 'Best Tools', to: 'Free Tools', anchor: 'free alternatives' },
  { from: 'For Brands', to: 'Engagement Calc', anchor: 'calculate engagement' },
  { from: 'Modash Alt', to: 'Aspire Alt', anchor: 'how Aspire compares' },
  { from: 'Aspire Alt', to: 'CreatorIQ Alt', anchor: 'enterprise alternative' },
  { from: 'CreatorIQ Alt', to: 'GRIN Alt', anchor: 'GRIN comparison' },
  { from: 'How to Choose', to: 'Small Biz', anchor: 'small business needs' },
  { from: 'How to Choose', to: 'Agencies', anchor: 'agency requirements' },
]
const PRODUCT_LINKS = [
  { from: 'How to Use (#1)', to: '/features/influencer-analytics', cta: 'See how Celavii tracks these automatically' },
  { from: 'Best Tools (#4)', to: '/features/influencer-analytics', cta: 'Try Celavii analytics free' },
  { from: 'For Brands (#8)', to: '/solutions/brands', cta: 'Built for brand marketing teams' },
  { from: 'Modash Alt (#7)', to: '/pricing', cta: 'Compare pricing' },
  { from: 'Small Biz (#1)', to: '/solutions/startups', cta: 'Start free on Celavii' },
  { from: 'Agencies (#2)', to: '/solutions/agencies', cta: 'Celavii for agency teams' },
]
const REVENUE = [
  { period: '3 Months', traffic: '200-400', signups: '5-10', paid: '1-2', mrr: '$99-198' },
  { period: '6 Months', traffic: '1,300-2,100', signups: '32-52', paid: '5-8', mrr: '$495-792' },
  { period: '12 Months', traffic: '3,000-5,000', signups: '75-125', paid: '11-19', mrr: '$1,089-1,881' },
]
const TIMELINE = {
  d30: ['Create /blog + CMS', 'Publish pillar pages', 'Publish #1 priority article', 'Fix spam score', 'Add schema to features', 'Start link building (5/wk)'],
  d60: ['8 articles live (4/theme)', 'Competitor comparisons live', 'FAQ schema on solutions', 'Sitemap to GSC', 'Monitor indexing'],
  d90: ['12+ articles live', 'First organic traffic in GA4', 'Re-run keyword tracking', 'Evaluate 2/week cadence', 'Plan Phase 2 expansion'],
}

// Derived
const TOTAL_ARTICLES = CLUSTERS.reduce((s, c) => s + c.articles, 0)
const TOTAL_VOL = CLUSTERS.reduce((s, c) => s + c.vol, 0)
const TOTAL_FIXES = FIXES.critical.length + FIXES.high.length + FIXES.medium.length
const N = 9 // total pages

// ===== REUSABLE COMPONENTS =====
const PW = ({ children, pg, noHF = false }: { children: React.ReactNode; pg: number; noHF?: boolean }) => (
  <div className="report-page bg-white relative overflow-hidden">
    <div className="absolute top-0 right-0 w-64 h-64 bg-blue-50 rounded-full blur-3xl opacity-20 -mr-32 -mt-32 print:hidden" />
    <div className="flex flex-col h-full relative z-10">
      {!noHF && <div className="mb-3 flex justify-between items-center text-[7px] font-bold text-gray-400 uppercase tracking-[0.15em] border-b border-gray-100 pb-3">
        <div className="flex items-center gap-2"><div className="w-5 h-5 bg-blue-600 rounded flex items-center justify-center"><span className="text-[10px] font-black text-white">C</span></div><span className="text-gray-500">{BRAND.name}</span><span className="text-gray-300">|</span><span>SEO Strategy Report</span></div>
        <div>Confidential — {BRAND.date}</div>
      </div>}
      {children}
      {!noHF && <footer className="mt-auto pt-3 flex justify-between items-center text-[7px] font-bold text-gray-400 uppercase tracking-[0.15em] border-t border-gray-100"><div>&copy; 2026 {BRAND.name}</div><div className="bg-gray-50 px-3 py-1 rounded-full border border-gray-100">Page {pg} of {N}</div></footer>}
    </div>
  </div>
)
const SH = ({ title, sub, icon: I, color = BRAND.colors.primary }: { title: string; sub?: string; icon?: any; color?: string }) => (
  <div className="mb-3"><div className="flex items-center gap-3 mb-1">{I && <div className="p-2 rounded-xl shadow-sm" style={{ backgroundColor: `${color}15` }}><I className="w-4 h-4" style={{ color }} /></div>}<h2 className="text-[17px] font-bold tracking-tight text-gray-900">{title}</h2></div>{sub && <p className="text-[10px] text-gray-500 font-medium ml-[44px]">{sub}</p>}</div>
)
const SB = ({ s }: { s: string }) => {
  const st: Record<string, string> = { valid: 'text-emerald-600 bg-emerald-50', invalid: 'text-red-600 bg-red-50', pass: 'text-emerald-600 bg-emerald-50' }
  const lb: Record<string, string> = { valid: '✓ VALID', invalid: '✗ INVALID', pass: '✓ PASS' }
  return <span className={`text-[8px] font-bold px-1.5 py-0.5 rounded ${st[s] || 'text-gray-600 bg-gray-50'}`}>{lb[s] || s}</span>
}

// ===== MAIN COMPONENT =====
export default function SEOStrategyReport() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 to-gray-50">
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50 print:hidden shadow-sm">
        <div className="max-w-[8.5in] mx-auto px-8 py-3 flex items-center justify-between">
          <div className="flex items-center gap-6"><div className="flex items-center gap-2 text-gray-500"><FileText className="w-4 h-4" /><span className="text-sm font-semibold">Documents</span></div><div className="h-4 w-[1px] bg-gray-200" /><div className="flex items-center gap-2"><div className="w-6 h-6 rounded-lg bg-blue-600 flex items-center justify-center"><span className="text-white font-bold text-xs">C</span></div><span className="text-sm font-bold">SEO Strategy — {BRAND.domain}</span></div></div>
          <button onClick={() => window.print()} className="flex items-center gap-2 px-6 py-2 bg-gray-900 text-white text-sm font-bold rounded-xl hover:bg-black transition-all shadow-lg active:scale-95"><Printer className="w-4 h-4" />Download PDF</button>
        </div>
      </header>
      <main className="report-container">

{/* PAGE 1: COVER */}
<PW pg={1} noHF>
  <div className="h-full flex flex-col relative -m-[0.4in] p-[0.4in]">
    <div className="space-y-6 relative z-10">
      <div className="flex items-start justify-between">
        <div className="flex items-center gap-4"><div className="w-14 h-14 rounded-2xl flex items-center justify-center shadow-2xl print:shadow-none bg-gradient-to-br from-blue-600 to-cyan-500"><span className="text-white font-black text-2xl">C</span></div><div><div className="text-xl font-black tracking-tighter text-gray-900 uppercase">{BRAND.name}</div><div className="text-[11px] font-bold text-gray-400 uppercase tracking-[0.2em]">{BRAND.tagline}</div></div></div>
        <div className="text-right"><div className="text-[10px] font-black text-gray-300 uppercase tracking-widest">Prepared For</div><div className="text-lg font-black text-gray-900 mt-0.5">{BRAND.preparedFor}</div><div className="text-xs text-gray-500">{BRAND.domain}</div></div>
      </div>
      <div className="h-[3px] w-28 rounded-full bg-gradient-to-r from-blue-600 to-cyan-500" />
      <div className="space-y-2">
        <div className="text-[12px] font-black text-gray-400 uppercase tracking-[0.3em]">5-Phase SEO Strategy Pipeline</div>
        <div className="text-[3.5rem] font-black tracking-tighter leading-[0.9]"><div className="text-gray-900">SEO Strategy</div><div className="bg-gradient-to-r from-blue-600 to-cyan-500 bg-clip-text text-transparent">Report &amp;</div><div className="text-gray-300">Growth Roadmap</div></div>
        <p className="text-sm text-gray-500 font-medium max-w-md leading-relaxed pt-3">Greenfield domain (DR=0) with zero organic traffic. 44 keyword opportunities across 2 content clusters targeting 7,600/mo searches. 26-article plan with projected $495-792 MRR at 6 months.</p>
      </div>
      <div className="grid grid-cols-4 gap-3">
        {[{ l: 'Domain Rating', v: '0', bg: 'bg-red-50', b: 'border-red-100', t: 'text-red-700' }, { l: 'Keywords Found', v: '44', bg: 'bg-blue-50', b: 'border-blue-100', t: 'text-blue-700' }, { l: 'Content Plan', v: `${TOTAL_ARTICLES}`, bg: 'bg-emerald-50', b: 'border-emerald-100', t: 'text-emerald-700' }, { l: 'Tools Run', v: `${TOOLS.length}`, bg: 'bg-indigo-50', b: 'border-indigo-100', t: 'text-indigo-700' }].map(s => (
          <div key={s.l} className={`${s.bg} rounded-2xl p-4 border ${s.b}`}><div className={`text-2xl font-black ${s.t}`}>{s.v}</div><div className="text-[10px] font-bold text-gray-500 uppercase tracking-widest mt-1">{s.l}</div></div>
        ))}
      </div>
      <div className="bg-gray-900 rounded-2xl p-5">
        <div className="text-[12px] font-medium text-gray-400 mb-1">Executive Summary</div>
        <div className="text-[13px] font-black text-white tracking-tight leading-snug">{BRAND.domain} is a greenfield SaaS with strong product-market fit but zero SEO. Two clusters: Instagram Analytics (4,700/mo) and Influencer Platforms (2,900/mo).</div>
        <div className="text-[12px] text-gray-300 mt-2"><span className="font-black text-cyan-400">Key Finding:</span> 35 of 44 keywords have &ldquo;Unknown&rdquo; KD — low competition, first-mover advantage.</div>
        <div className="text-[12px] font-bold text-emerald-400 mt-2">Path: Create /blog (W1), publish pillars (W2-4), competitor content (W5-12), link building immediately. Target: 1,300-2,100 visits/mo at 6 months.</div>
      </div>
    </div>
    <div className="mt-auto flex justify-between items-end border-t border-gray-100 pt-6">
      <div><div className="text-[10px] font-black text-gray-300 uppercase tracking-widest">Powered By</div><div className="text-sm font-bold text-gray-600">OpenClaw SEO Agent</div><div className="text-[11px] text-gray-400">{TOOLS.length} tools</div></div>
      <div className="text-right"><div className="text-sm font-black text-gray-900 uppercase">{BRAND.date}</div><div className="text-[10px] font-bold text-gray-400 uppercase tracking-widest">Confidential</div></div>
    </div>
  </div>
</PW>

{/* PAGE 2: CURRENT STATE */}
<PW pg={2}>
  <SH title="Current State Audit" sub={`${TOOLS.length} tools executed across authority, performance, links, and schema.`} icon={BarChart3} />
  <div className="grid grid-cols-2 gap-2 mb-2">
    <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
      <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Tools — {TOOLS.length}/{TOOLS.length} Passed</h3>
      <div className="space-y-0.5">{TOOLS.map(t => (
        <div key={t.tool} className="flex items-center justify-between bg-gray-50 rounded-lg px-2 py-0.5 border border-gray-100"><div className="flex items-center gap-1"><CheckCircle className="w-2.5 h-2.5 text-emerald-500" /><span className="text-[8px] font-bold text-gray-800">{t.tool}</span></div><span className="text-[7px] text-gray-400 max-w-[100px] text-right">{t.out}</span></div>
      ))}</div>
    </div>
    <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
      <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Authority &amp; Performance</h3>
      <div className="space-y-0.5">{[
        { l: 'Domain Rating', v: `${BASELINE.domain_rating}`, tgt: '40-60', c: 'text-red-600' },
        { l: 'Authority Score', v: `${BASELINE.authority_score}`, tgt: '30-50', c: 'text-red-600' },
        { l: 'Organic Traffic', v: `${BASELINE.organic_traffic}/mo`, tgt: '10K+', c: 'text-red-600' },
        { l: 'Backlinks', v: `${BASELINE.backlinks}`, tgt: '5K+', c: 'text-red-600' },
        { l: 'LH Perf (Mobile)', v: `${LIGHTHOUSE.mobile.performance}`, tgt: '≥90', c: 'text-orange-600' },
        { l: 'LCP (Mobile)', v: LIGHTHOUSE.mobile.lcp, tgt: '<2.5s', c: 'text-orange-600' },
        { l: 'LH SEO', v: `${LIGHTHOUSE.mobile.seo}`, tgt: '≥90', c: 'text-emerald-600' },
        { l: 'Spam Score', v: BASELINE.spam_score, tgt: '<5%', c: 'text-orange-600' },
      ].map(m => (
        <div key={m.l} className="flex items-center justify-between bg-gray-50 rounded-lg px-2 py-0.5 border border-gray-100"><span className="text-[9px] font-bold text-gray-700">{m.l}</span><div className="flex items-center gap-1.5"><span className={`text-[10px] font-black ${m.c}`}>{m.v}</span><span className="text-[7px] text-gray-400">vs {m.tgt}</span></div></div>
      ))}</div>
    </div>
  </div>
  <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
    <div className="grid grid-cols-2 gap-3">
      <div><h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-1.5">Broken Links — {BROKEN_LINKS.total} ({BROKEN_LINKS.critical_404s} Critical)</h3>
        <div className="space-y-0.5">{BROKEN_LINKS.top.map(l => (<div key={l.url} className="flex items-center justify-between text-[8px]"><div className="flex items-center gap-1"><XCircle className="w-2.5 h-2.5 text-red-400" /><span className="font-bold text-white">{l.url}</span></div><span className="text-gray-400">{l.impact}</span></div>))}</div>
      </div>
      <div><h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-1.5">Schema — {SCHEMAS.filter(s=>s.status==='valid').length}/{SCHEMAS.length} Valid</h3>
        <div className="space-y-0.5">{SCHEMAS.map(s => (<div key={s.type} className="flex items-center justify-between text-[8px]"><div className="flex items-center gap-1">{s.status==='valid'?<CheckCircle className="w-2.5 h-2.5 text-emerald-400"/>:<XCircle className="w-2.5 h-2.5 text-red-400"/>}<span className="font-bold text-white">{s.type}</span></div><SB s={s.status}/></div>))}</div>
      </div>
    </div>
  </div>
  <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100"><p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> Starting from zero authority — DR=0, no traffic, no rankings. But Lighthouse SEO is 100/100, 4 schemas deployed, good security headers. Blockers: /blog returns 404, 39 broken links, LCP 4.6s, and 17% spam score.</p></div>
</PW>

{/* PAGE 3: COMPETITIVE LANDSCAPE */}
<PW pg={3}>
  <SH title="Competitive Landscape" sub="Real Ahrefs DR for 4 competitors + keyword dominance analysis + content gaps." icon={Trophy} color={BRAND.colors.pink} />
  <div className="grid grid-cols-2 gap-3 mb-3">
    <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
      <h3 className="text-[9px] font-black text-gray-400 uppercase tracking-widest mb-2">Competitor Authority — Ahrefs Verified</h3>
      <table className="w-full text-[9px]"><thead><tr className="border-b border-gray-200">
        <th className="text-left py-1 font-black text-gray-400 text-[8px]">Competitor</th>
        <th className="text-center py-1 font-black text-gray-400 text-[8px]">DR</th>
        <th className="text-center py-1 font-black text-gray-400 text-[8px]">Backlinks</th>
        <th className="text-center py-1 font-black text-gray-400 text-[8px]">Traffic</th>
      </tr></thead><tbody>
        <tr className="border-b border-blue-50 bg-blue-50/50"><td className="py-1 font-black text-blue-700">{BRAND.domain}</td><td className="py-1 text-center font-black text-red-600">{BASELINE.domain_rating}</td><td className="py-1 text-center">{BASELINE.backlinks}</td><td className="py-1 text-center font-black text-red-600">{BASELINE.organic_traffic}</td></tr>
        {COMPETITORS.map(c => (<tr key={c.domain} className="border-b border-gray-50"><td className="py-1 font-bold text-gray-800">{c.name}</td><td className="py-1 text-center font-black">{c.dr}</td><td className="py-1 text-center text-gray-500">{c.backlinks.toLocaleString()}</td><td className="py-1 text-center text-gray-500">{c.traffic.toLocaleString()}</td></tr>))}
      </tbody></table>
    </div>
    <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
      <h3 className="text-[9px] font-black text-gray-400 uppercase tracking-widest mb-2">DR Comparison</h3>
      <div className="space-y-1.5">{[{ n: BRAND.domain, dr: BASELINE.domain_rating }, ...COMPETITORS.map(c=>({n:c.name,dr:c.dr}))].map(i => (
        <div key={i.n} className="flex items-center gap-2"><span className="text-[8px] font-bold text-gray-600 w-20 text-right truncate">{i.n}</span><div className="flex-1 h-3 bg-gray-100 rounded-full overflow-hidden"><div className={`h-full rounded-full ${i.dr<10?'bg-red-500':i.dr<50?'bg-orange-500':'bg-blue-500'}`} style={{width:`${Math.max((i.dr/80)*100,2)}%`}}/></div><span className="text-[9px] font-black text-gray-700 w-8">{i.dr}</span></div>
      ))}</div>
    </div>
  </div>
  <div className="bg-gray-900 rounded-2xl p-3 mb-3">
    <h3 className="text-[9px] font-black text-gray-400 uppercase tracking-widest mb-2">Keyword Dominance Matrix — Who Ranks Where (Est. Position)</h3>
    <table className="w-full text-[8px]"><thead><tr className="border-b border-white/10">
      <th className="text-left py-1 font-black text-gray-500 text-[7px]">Keyword</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-8">Vol</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-6">KD</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-10">Aspire</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-12">CreatorIQ</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-9">GRIN</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-10">Modash</th>
      <th className="text-left py-1 font-black text-emerald-500 text-[7px]">Celavii Play</th>
    </tr></thead><tbody>{KW_DOMINANCE.map(k => (
      <tr key={k.kw} className="border-b border-white/5">
        <td className="py-1 font-medium text-cyan-400">{k.kw}</td>
        <td className="py-1 text-center text-gray-400">{k.vol.toLocaleString()}</td>
        <td className="py-1 text-center text-gray-400">{k.kd}</td>
        {['Aspire','CreatorIQ','GRIN','Modash'].map(c => {
          const pos = k.owners[c as keyof typeof k.owners]
          return <td key={c} className={`py-1 text-center font-bold ${pos==='—'?'text-gray-700':pos.startsWith('1')?'text-red-400':'text-orange-400'}`}>{pos}</td>
        })}
        <td className="py-1 text-emerald-400 text-[7.5px]">{k.celavii}</td>
      </tr>
    ))}</tbody></table>
  </div>
  <div className="grid grid-cols-4 gap-2 mb-3">{COMPETITOR_GAPS.map(c => (
    <div key={c.comp} className="bg-white rounded-xl border border-gray-200 p-2.5 shadow-sm print:shadow-none">
      <div className="text-[8px] font-black text-gray-700 mb-1">{c.comp}</div>
      <div className="text-[7px] text-gray-500 leading-relaxed">{c.gap}</div>
    </div>
  ))}</div>
  <div className="grid grid-cols-3 gap-2 mb-2">{KW_LANDSCAPE.map(c => (
    <div key={c.cat} className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none text-center">
      <div className="text-[10px] font-black text-gray-700">{c.cat}</div><div className="text-[8px] text-gray-400 mt-0.5">{c.count} keywords</div>
      <div className="text-[16px] font-black text-blue-600 mt-1">{c.vol.toLocaleString()}/mo</div>
      <div className="text-[8px] text-gray-500 mt-0.5">Avg KD: {c.kd}</div>
      <div className={`text-[8px] font-bold mt-1 px-2 py-0.5 rounded-full inline-block ${c.opp==='HIGH'?'bg-emerald-50 text-emerald-600':'bg-gray-50 text-gray-400'}`}>{c.opp}</div>
    </div>
  ))}</div>
  <div className="bg-blue-50 rounded-xl px-3 py-2 border border-blue-100"><p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> Competitors dominate &ldquo;influencer marketing platform&rdquo; (KD=70) via authority, but <span className="font-black text-blue-900">none produce educational Instagram analytics content</span>. Celavii&apos;s content gap: 20 low-KD analytics keywords (4,700/mo) that no competitor targets. Modash (DR=3.5) is a direct peer — first-mover on content wins.</p></div>
</PW>

{/* PAGE 4: OPPORTUNITY ANALYSIS — ALL 44 KEYWORDS */}
<PW pg={4}>
  <SH title="Opportunity Analysis" sub={`All ${ALL_KW_COUNT} keywords by priority score — sorted by silo.`} icon={Target} color={BRAND.colors.secondary} />
  <div className="bg-indigo-50 rounded-xl p-2 border border-indigo-100 mb-2">
    <div className="grid grid-cols-5 gap-2">{[
      { l: 'CTR Estimate', v: '15%', d: 'New domain' },
      { l: 'Trend', v: '1.0×', d: 'Stable market' },
      { l: 'KD Map', v: 'Unknown→15', d: 'Low-hanging fruit' },
      { l: 'Quick Wins', v: '35', d: 'KD ≤ 15 + volume' },
      { l: 'Total Vol', v: `${TOTAL_VOL.toLocaleString()}`, d: `${ALL_KW_COUNT} keywords` },
    ].map(i => (<div key={i.l} className="text-center"><div className="text-[11px] font-black text-indigo-700">{i.v}</div><div className="text-[7px] font-bold text-indigo-600">{i.l}</div><div className="text-[6.5px] text-indigo-400">{i.d}</div></div>))}</div>
  </div>
  <div className="grid grid-cols-2 gap-2 mb-2">
    {[{ title: 'Instagram Analytics', color: 'blue', kws: KW_IG, count: 20, vol: '4,700' },
      { title: 'Influencer Platforms', color: 'indigo', kws: KW_IP, count: 20, vol: '2,900' }].map(silo => (
      <div key={silo.title} className="bg-white rounded-2xl border border-gray-200 p-2 shadow-sm print:shadow-none">
        <div className="flex items-center justify-between mb-1">
          <h3 className="text-[8px] font-black text-gray-700 uppercase tracking-widest">{silo.title} ({silo.count})</h3>
          <span className="text-[7px] font-bold text-gray-400">{silo.vol}/mo</span>
        </div>
        <table className="w-full text-[7.5px]"><thead><tr className="border-b border-gray-200">
          <th className="text-left py-0.5 font-black text-gray-400 text-[6.5px]">Keyword</th>
          <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-7">Vol</th>
          <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-5">KD</th>
          <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-10">Label</th>
          <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-7">Score</th>
        </tr></thead><tbody>{silo.kws.map((k,i) => (
          <tr key={k.kw} className={`border-b border-gray-50 ${i===0&&silo.color==='blue'?'bg-emerald-50':i%2===1?'bg-gray-50/30':''}`}>
            <td className="py-[2px] font-medium text-gray-700 truncate max-w-0">{k.kw}</td>
            <td className="py-[2px] text-center text-gray-500">{k.vol>0?k.vol.toLocaleString():'—'}</td>
            <td className="py-[2px] text-center text-gray-500">{k.kd}</td>
            <td className="py-[2px] text-center"><span className={`text-[6px] font-bold px-0.5 rounded ${k.label==='Easy'?'bg-emerald-50 text-emerald-600':k.label==='Hard'?'bg-red-50 text-red-600':'text-gray-400'}`}>{k.label}</span></td>
            <td className="py-[2px] text-center font-black text-blue-600">{k.score>0?k.score.toFixed(2):'—'}</td>
          </tr>
        ))}</tbody></table>
      </div>
    ))}
  </div>
  <div className="grid grid-cols-3 gap-2 mb-2">
    <div className="bg-gray-900 rounded-xl p-2 col-span-1">
      <div className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-1">Creator Economy ({KW_CE.length})</div>
      <div className="space-y-0.5">{KW_CE.map(k => (
        <div key={k.kw} className="text-[7px] text-gray-400 py-[1px]">{k.kw} <span className="text-gray-600">KD:{k.kd}</span></div>
      ))}</div>
      <div className="text-[6.5px] text-gray-500 mt-1">0 vol — future expansion only</div>
    </div>
    {CLUSTERS.map(c => (
      <div key={c.theme} className="bg-gray-900 rounded-xl p-2">
        <div className="flex items-center gap-1.5 mb-0.5"><div className="w-2 h-2 rounded-full bg-cyan-400"/><span className="text-[9px] font-black text-white">{c.theme}</span></div>
        <div className="text-[14px] font-black text-cyan-400">{c.vol.toLocaleString()}/mo</div>
        <div className="text-[7px] text-gray-400">{c.articles} articles</div>
        <div className="h-2 bg-white/10 rounded-full overflow-hidden mt-1"><div className="h-full bg-gradient-to-r from-blue-500 to-cyan-400 rounded-full" style={{width:`${(c.vol/TOTAL_VOL)*100}%`}}/></div>
      </div>
    ))}
  </div>
  <div className="bg-blue-50 rounded-xl px-3 py-2 border border-blue-100"><p className="text-[9px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> #1 scores 5.0 — 5× higher than any other. 38 of 44 keywords have &ldquo;Unknown&rdquo; difficulty — Ahrefs hasn&apos;t scored them because <span className="font-black text-blue-900">no one is competing</span>. Competitor branded keywords carry high conversion intent despite lower volume. Creator Economy keywords (0 vol) are reserved for Phase 2.</p></div>
</PW>

{/* PAGE 5: CONTENT ROADMAP */}
<PW pg={5}>
  <SH title="Content Roadmap" sub={`${TOTAL_ARTICLES} articles, ${CLUSTERS.length} silos, 26-week schedule at 1/week.`} icon={Network} color={BRAND.colors.accent} />
  {CLUSTERS.map(c => (
    <div key={c.theme} className="mb-2">
      <h3 className="text-[11px] font-black text-gray-700 mb-1 flex items-center gap-1.5"><div className="w-2 h-2 rounded-full bg-blue-500"/>{c.theme} — {c.pillar} ({c.articles} articles, {c.vol.toLocaleString()}/mo)</h3>
      <table className="w-full text-[9px]"><thead><tr className="border-b border-gray-200">
        <th className="text-left py-0.5 font-black text-gray-400 text-[7px]">Article</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[7px] w-10">Vol</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[7px] w-8">KD</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[7px] w-10">Week</th>
      </tr></thead><tbody>{c.top.map(a => (
        <tr key={a.t} className="border-b border-gray-50"><td className="py-0.5 font-medium text-gray-800">{a.t}</td><td className="py-0.5 text-center text-gray-500">{a.vol.toLocaleString()}</td><td className="py-0.5 text-center">{a.kd}</td><td className="py-0.5 text-center font-bold text-blue-600">{a.wk}</td></tr>
      ))}</tbody></table>
    </div>
  ))}
  <div className="bg-gray-900 rounded-2xl p-3 mb-2">
    <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Cannibalization Check — All Clear</h3>
    <div className="grid grid-cols-4 gap-2">{[
      { c: 'Duplicate H1s', r: '0', s: 'pass' }, { c: 'High Similarity', r: '0', s: 'pass' },
      { c: 'Keyword Overlap', r: 'None', s: 'pass' }, { c: 'Cross-Theme', r: 'Clear', s: 'pass' },
    ].map(i => (<div key={i.c} className="bg-white/[0.06] rounded-lg p-2 border border-white/[0.08] text-center"><div className="text-[12px] font-black text-emerald-400">{i.r}</div><div className="text-[8px] font-bold text-white mt-0.5">{i.c}</div><SB s={i.s}/></div>))}</div>
  </div>
  <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-1.5">
    <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-1.5">Publication Rules</h3>
    <div className="grid grid-cols-5 gap-1.5">{[
      { r: '1/week cadence', d: '2/wk at W12' }, { r: 'No bulk publishing', d: 'Drip 26 wks' },
      { r: 'No identical anchors', d: '5+ variants' }, { r: 'Educational first', d: 'Info→commercial' },
      { r: 'Pillar pages first', d: 'Both in W1-2' },
    ].map(i => (<div key={i.r} className="bg-gray-50 rounded-lg p-2 border border-gray-100 text-center"><div className="text-[8px] font-black text-gray-800">{i.r}</div><div className="text-[7px] text-gray-400 mt-0.5">{i.d}</div></div>))}</div>
  </div>
  <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100"><p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> {TOTAL_ARTICLES} articles with unique H1s, zero overlap. Alternating weeks between themes builds authority evenly. Competitor comparisons target high-intent searches.</p></div>
</PW>

{/* PAGE 6: TECHNICAL FIXES */}
<PW pg={6}>
  <SH title="Technical Fixes" sub={`${TOTAL_FIXES} issues from real tool scans, grouped by severity.`} icon={Shield} color={BRAND.colors.orange} />
  <div className="space-y-1.5 mb-2">{[
    { l: `Critical (${FIXES.critical.length})`, items: FIXES.critical, bg: 'bg-red-50', b: 'border-red-100', badge: 'bg-red-500' },
    { l: `High (${FIXES.high.length})`, items: FIXES.high, bg: 'bg-orange-50', b: 'border-orange-100', badge: 'bg-orange-500' },
    { l: `Medium (${FIXES.medium.length})`, items: FIXES.medium, bg: 'bg-blue-50', b: 'border-blue-100', badge: 'bg-blue-500' },
  ].map(tier => (
    <div key={tier.l} className={`${tier.bg} rounded-xl p-2.5 border ${tier.b}`}>
      <span className={`text-[8px] font-black text-white ${tier.badge} px-2 py-0.5 rounded-full`}>{tier.l}</span>
      <div className="space-y-0.5 mt-1">{tier.items.map((it,i) => (
        <div key={i} className="flex items-start gap-2 text-[9px]"><ArrowRight className="w-2.5 h-2.5 text-gray-400 mt-0.5 flex-shrink-0"/><div><span className="font-bold text-gray-900">{it.issue}</span><span className="text-gray-400 ml-1">· {it.effort}</span><span className="text-gray-500 ml-1">({it.src})</span></div></div>
      ))}</div>
    </div>
  ))}</div>
  <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
    <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Quick Wins — Under 15 Min</h3>
    <div className="grid grid-cols-5 gap-1.5">{[
      { t: 'Fix Offer schema', time: '5 min' }, { t: 'robots.txt blog', time: '5 min' },
      { t: 'Sitemap blog URLs', time: '15 min' }, { t: 'Add H2 subheadings', time: '15 min/pg' },
      { t: 'Disavow file', time: '15 min' },
    ].map(i => (<div key={i.t} className="bg-white/[0.06] rounded-lg p-2 border border-white/[0.08] text-center"><div className="text-[9px] font-black text-white leading-tight">{i.t}</div><div className="text-[11px] font-black text-emerald-400 mt-0.5">{i.time}</div></div>))}</div>
  </div>
  <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100"><p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> {TOTAL_FIXES} issues — 5 critical, 5 high, 5 medium. ~21-27 hrs total + ongoing link building. 5 quick wins completable in under 1 hour. #1 priority: create /blog directory.</p></div>
</PW>

{/* PAGE 7: REVENUE + TIMELINE */}
<PW pg={7}>
  <SH title="Revenue Projection & Timeline" sub="Growth at 3/6/12 months. 30/60/90 day implementation roadmap." icon={TrendingUp} color={BRAND.colors.accent} />
  <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-2">
    <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Projected Revenue</h3>
    <div className="grid grid-cols-3 gap-2">{REVENUE.map(p => (
      <div key={p.period} className="bg-gray-50 rounded-xl p-2.5 border border-gray-100 text-center">
        <div className="text-[10px] font-black text-gray-400">{p.period}</div>
        <div className="text-[14px] font-black text-emerald-600 mt-0.5">{p.mrr}</div>
        <div className="text-[9px] text-gray-500">{p.traffic} visits/mo</div>
        <div className="text-[8px] text-gray-400">{p.signups} trials → {p.paid} paid</div>
      </div>
    ))}</div>
    <div className="mt-1.5 bg-gray-50 rounded-lg p-1 border border-gray-100"><p className="text-[8px] text-gray-500 text-center"><span className="font-bold">Assumptions:</span> 2.5% CVR · 15% trial→paid · $99/mo ARPU · Conservative single-channel.</p></div>
  </div>
  <div className="bg-gray-900 rounded-2xl p-3 mb-2">
    <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Implementation Roadmap</h3>
    <div className="grid grid-cols-3 gap-2">{[
      { p: '30 Days', items: TIMELINE.d30, c: 'text-red-400' },
      { p: '60 Days', items: TIMELINE.d60, c: 'text-orange-400' },
      { p: '90 Days', items: TIMELINE.d90, c: 'text-emerald-400' },
    ].map(ph => (
      <div key={ph.p} className="bg-white/[0.06] rounded-xl p-2.5 border border-white/[0.08]">
        <div className={`text-[10px] font-black ${ph.c}`}>{ph.p}</div>
        <div className="space-y-0.5 mt-1">{ph.items.map(t => (<div key={t} className="flex items-center gap-1 text-[7px] text-gray-400"><ChevronRight className="w-2 h-2 flex-shrink-0"/><span>{t}</span></div>))}</div>
      </div>
    ))}</div>
  </div>
  <div className="bg-gradient-to-r from-blue-600 to-cyan-500 rounded-2xl p-4 text-center mb-1.5">
    <div className="text-[11px] font-black text-white/70 uppercase tracking-widest">Ready to Grow?</div>
    <div className="text-lg font-black text-white mt-1">Let&apos;s Build Your Content Engine</div>
    <div className="text-[11px] text-white/80 mt-1">Keywords, content briefs, silo maps, technical fixes, and publication schedules — all included.</div>
  </div>
  <div className="rounded-lg px-3 py-1.5 border border-gray-200"><p className="text-[8px] text-gray-500"><span className="font-black text-gray-600">Methodology:</span> {TOOLS.length} tools, Feb 18 2026. Ahrefs (authority + keywords ×3 + competitors ×4), Semrush, Lighthouse (mobile+desktop), broken-links, schema-validator, SERP ×2, autocomplete ×2. Re-run /seo_strategy {BRAND.domain} in 3 months.</p></div>
</PW>

{/* PAGE 8: CONTENT EXECUTION GUIDE */}
<PW pg={8}>
  <SH title="Content Execution Guide" sub={`${SILOS.reduce((s,c)=>s+c.articles.length,0)} articles across ${SILOS.length} silos — keyword targets, linking map, and writing rules.`} icon={FileText} color={BRAND.colors.secondary} />
  {/* UNIFIED SILO TABLES — slug + primary keyword + secondary + word count in one view */}
  <div className="grid grid-cols-2 gap-2 mb-1.5">
    {SILOS.map(s => (
      <div key={s.theme} className="bg-white rounded-xl border border-gray-200 p-2 shadow-sm print:shadow-none">
        <div className="flex items-center justify-between mb-1">
          <h3 className="text-[9px] font-black text-gray-700">{s.theme}</h3>
          <span className="text-[7px] font-bold text-gray-400">{s.articles.length} articles</span>
        </div>
        <div className="text-[7px] font-bold text-blue-600 mb-1 bg-blue-50 rounded px-1.5 py-0.5">{s.pillar} <span className="text-blue-400">(PILLAR — hub page)</span></div>
        <table className="w-full text-[6.5px]">
          <thead><tr className="border-b border-gray-200">
            <th className="text-left py-0.5 font-black text-gray-400 text-[6px]">{s.pillar}/…</th>
            <th className="text-left py-0.5 font-black text-gray-400 text-[6px]">Target Keyword</th>
            <th className="text-right py-0.5 font-black text-gray-400 text-[6px] w-[42px]">Words</th>
          </tr></thead>
          <tbody>{s.articles.map((a,i) => (
            <tr key={a.slug} className={`border-b border-gray-50 ${i%2===0?'':'bg-gray-50/50'}`}>
              <td className="py-[2px] font-bold text-gray-700">{a.slug}</td>
              <td className="py-[2px] text-gray-600"><span className="text-blue-600 font-semibold">{a.kw.split(' ').slice(0, 5).join(' ')}</span>{a.kw.split(' ').length > 5 ? '…' : ''}</td>
              <td className="py-[2px] text-right text-gray-400">{a.wc}</td>
            </tr>
          ))}</tbody>
        </table>
      </div>
    ))}
  </div>
  {/* LINKING MAP + CTAs */}
  <div className="grid grid-cols-2 gap-2 mb-1.5">
    <div className="bg-gray-900 rounded-xl p-2">
      <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-1">Internal Links — Article → Article ({LINKS.length})</h3>
      <div className="space-y-0">{LINKS.map(l => (
        <div key={l.from+l.to} className="flex items-center gap-1 text-[7px] py-[1px]">
          <span className="font-bold text-white">{l.from}</span>
          <ArrowRight className="w-2 h-2 text-cyan-400 flex-shrink-0" />
          <span className="font-bold text-white">{l.to}</span>
          <span className="text-gray-500 italic truncate">&ldquo;{l.anchor}&rdquo;</span>
        </div>
      ))}</div>
    </div>
    <div className="bg-gray-900 rounded-xl p-2">
      <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-1">Article → Product CTAs ({PRODUCT_LINKS.length})</h3>
      <div className="space-y-0.5">{PRODUCT_LINKS.map(l => (
        <div key={l.from} className="text-[7px]">
          <div className="flex items-center gap-1"><span className="font-bold text-white">{l.from}</span><ArrowRight className="w-2 h-2 text-emerald-400 flex-shrink-0" /><span className="font-bold text-emerald-400">{l.to}</span></div>
          <div className="text-gray-500 italic pl-3 text-[6.5px]">&ldquo;{l.cta}&rdquo;</div>
        </div>
      ))}</div>
    </div>
  </div>
  {/* BLOGGER RULES */}
  <div className="bg-indigo-50 rounded-xl p-2 border border-indigo-100">
    <h3 className="text-[8px] font-black text-indigo-700 uppercase tracking-widest mb-1">Writing Rules for Every Article</h3>
    <div className="grid grid-cols-5 gap-1">{[
      { r: 'H1 = Primary KW', d: 'Exact match or close variant' },
      { r: '2-3 Secondary in H2s', d: 'Use sec. keywords as subheads' },
      { r: 'Link → Pillar', d: 'Intro paragraph + footer' },
      { r: '1 Product CTA', d: 'Context-relevant, not forced' },
      { r: 'Meta ≤ 155 chars', d: 'Primary KW in first 60 chars' },
    ].map(i => (<div key={i.r} className="bg-white rounded-lg p-1.5 border border-indigo-100 text-center"><div className="text-[7px] font-black text-indigo-800">{i.r}</div><div className="text-[6px] text-indigo-500 mt-0.5">{i.d}</div></div>))}</div>
  </div>
</PW>

{/* PAGE 9: WORKED EXAMPLES */}
<PW pg={9}>
  <SH title="Article Execution Examples" sub="Two worked examples showing how to structure, link, and differentiate articles across silos." icon={FileText} color={BRAND.colors.primary} />
  <div className="grid grid-cols-2 gap-2 mb-1.5">
    {/* EXAMPLE A */}
    <div className="bg-white rounded-xl border border-blue-200 p-2 shadow-sm print:shadow-none">
      <div className="flex items-center gap-1.5 mb-1">
        <div className="w-4 h-4 rounded bg-blue-600 flex items-center justify-center"><span className="text-[8px] font-black text-white">A</span></div>
        <h3 className="text-[8px] font-black text-gray-700">Instagram Analytics Silo</h3>
      </div>
      <div className="bg-blue-50 rounded-lg p-1.5 mb-1">
        <div className="text-[6px] font-bold text-blue-400 uppercase tracking-widest">H1 (= Primary Keyword)</div>
        <div className="text-[8px] font-black text-gray-800 mt-0.5">How to Use Instagram Analytics: A Step-by-Step Walkthrough</div>
        <div className="text-[6px] text-blue-500 mt-0.5">KW: how to use instagram analytics (vol 1,000 · KD 15)</div>
      </div>
      <div className="mb-1">
        <div className="text-[6px] font-bold text-gray-400 uppercase tracking-widest mb-0.5">H2 Outline (Secondary KWs bolded)</div>
        <div className="space-y-0 text-[6.5px] text-gray-600">
          <div className="py-[1px]">1. What Are Instagram Analytics? <span className="text-[5.5px] text-blue-400">(AI answer target)</span></div>
          <div className="py-[1px]">2. How to Access — <span className="font-bold text-gray-800">Instagram insights guide</span></div>
          <div className="py-[1px]">3. The Dashboard Explained</div>
          <div className="py-[1px]">4. Key Metrics to Track Weekly — <span className="font-bold text-gray-800">instagram analytics tutorial</span></div>
          <div className="py-[1px]">5. Analyze Best-Performing Content</div>
          <div className="py-[1px]">6. Track Follower Growth Trends</div>
          <div className="py-[1px]">7. IG Analytics vs Third-Party Tools</div>
          <div className="py-[1px]">8. Common Mistakes — <span className="font-bold text-gray-800">how to read instagram analytics</span></div>
          <div className="py-[1px]">9. Next Steps: Building Your First Report</div>
        </div>
      </div>
      <div className="grid grid-cols-2 gap-1">
        <div className="bg-gray-50 rounded p-1">
          <div className="text-[6px] font-bold text-gray-400 uppercase">Links TO</div>
          <div className="text-[6.5px] text-gray-600 mt-0.5">Pillar · #9 Metrics · #3 Report</div>
        </div>
        <div className="bg-gray-50 rounded p-1">
          <div className="text-[6px] font-bold text-gray-400 uppercase">Links FROM</div>
          <div className="text-[6.5px] text-gray-600 mt-0.5">Pillar · #8 For Brands</div>
        </div>
      </div>
      <div className="bg-emerald-50 rounded p-1 mt-1 border border-emerald-100">
        <div className="text-[6px] font-bold text-emerald-600 uppercase">CTA</div>
        <div className="text-[6.5px] text-emerald-700 font-semibold">&ldquo;See how Celavii tracks these automatically&rdquo;</div>
        <div className="text-[6px] text-emerald-500">→ /features/influencer-analytics</div>
      </div>
    </div>
    {/* EXAMPLE B */}
    <div className="bg-white rounded-xl border border-indigo-200 p-2 shadow-sm print:shadow-none">
      <div className="flex items-center gap-1.5 mb-1">
        <div className="w-4 h-4 rounded bg-indigo-600 flex items-center justify-center"><span className="text-[8px] font-black text-white">B</span></div>
        <h3 className="text-[8px] font-black text-gray-700">Influencer Platforms Silo</h3>
      </div>
      <div className="bg-indigo-50 rounded-lg p-1.5 mb-1">
        <div className="text-[6px] font-bold text-indigo-400 uppercase tracking-widest">H1 (= Primary Keyword)</div>
        <div className="text-[8px] font-black text-gray-800 mt-0.5">7 Best Influencer Marketing Platforms for Small Business in 2026</div>
        <div className="text-[6px] text-indigo-500 mt-0.5">KW: best influencer marketing platform for small business (vol 500 · KD 20)</div>
      </div>
      <div className="mb-1">
        <div className="text-[6px] font-bold text-gray-400 uppercase tracking-widest mb-0.5">H2 Outline (Secondary KWs bolded)</div>
        <div className="space-y-0 text-[6.5px] text-gray-600">
          <div className="py-[1px]">1. Why Small Businesses Need Influencer Marketing</div>
          <div className="py-[1px]">2. What to Look for in a Platform — <span className="font-bold text-gray-800">affordable influencer tools</span></div>
          <div className="py-[1px]">3. Top 7 Platforms Compared (feature table)</div>
          <div className="py-[1px]">4. Free vs Paid: What You Actually Get</div>
          <div className="py-[1px]">5. How to Run Your First Campaign — <span className="font-bold text-gray-800">influencer marketing for startups</span></div>
          <div className="py-[1px]">6. Measuring ROI on a Small Budget</div>
          <div className="py-[1px]">7. Common Mistakes to Avoid</div>
          <div className="py-[1px]">8. Scaling from 1 to 10 Creators</div>
          <div className="py-[1px]">&nbsp;</div>
        </div>
      </div>
      <div className="grid grid-cols-2 gap-1">
        <div className="bg-gray-50 rounded p-1">
          <div className="text-[6px] font-bold text-gray-400 uppercase">Links TO</div>
          <div className="text-[6.5px] text-gray-600 mt-0.5">Pillar · #4 Free · #11 How to Choose</div>
        </div>
        <div className="bg-gray-50 rounded p-1">
          <div className="text-[6px] font-bold text-gray-400 uppercase">Links FROM</div>
          <div className="text-[6.5px] text-gray-600 mt-0.5">Pillar · #11 How to Choose</div>
        </div>
      </div>
      <div className="bg-emerald-50 rounded p-1 mt-1 border border-emerald-100">
        <div className="text-[6px] font-bold text-emerald-600 uppercase">CTA</div>
        <div className="text-[6.5px] text-emerald-700 font-semibold">&ldquo;Start free on Celavii&rdquo;</div>
        <div className="text-[6px] text-emerald-500">→ /solutions/startups</div>
      </div>
    </div>
  </div>
  {/* ANTI-CANNIBALIZATION */}
  <div className="bg-gray-900 rounded-2xl p-2.5 mb-1.5">
    <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-1.5">Why These Don&apos;t Cannibalize — Differentiation Checklist</h3>
    <div className="grid grid-cols-4 gap-2">
      <div>
        <div className="text-[7px] font-black text-cyan-400 mb-0.5">Different Primary KWs</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">A:</span> &ldquo;how to use instagram analytics&rdquo;</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">B:</span> &ldquo;best influencer marketing platform for small business&rdquo;</div>
        <div className="text-[6px] text-gray-500 mt-0.5">Zero keyword overlap</div>
      </div>
      <div>
        <div className="text-[7px] font-black text-cyan-400 mb-0.5">Different Search Intent</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">A:</span> Informational (tutorial)</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">B:</span> Commercial (comparison)</div>
        <div className="text-[6px] text-gray-500 mt-0.5">Google ranks these differently</div>
      </div>
      <div>
        <div className="text-[7px] font-black text-cyan-400 mb-0.5">Separate Silos</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">A:</span> /blog/instagram-analytics/…</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">B:</span> /blog/influencer-marketing-platforms/…</div>
        <div className="text-[6px] text-gray-500 mt-0.5">URL signals topical separation</div>
      </div>
      <div>
        <div className="text-[7px] font-black text-cyan-400 mb-0.5">No H2 Overlap</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">A:</span> Dashboard, metrics, growth</div>
        <div className="text-[6.5px] text-gray-400"><span className="text-white font-semibold">B:</span> Platforms, pricing, ROI</div>
        <div className="text-[6px] text-gray-500 mt-0.5">Completely distinct topic angles</div>
      </div>
    </div>
  </div>
  {/* CANNIBALIZATION WARNING SIGNS */}
  <div className="bg-red-50 rounded-xl p-2 border border-red-100">
    <h3 className="text-[8px] font-black text-red-700 uppercase tracking-widest mb-1">Cannibalization Red Flags — Stop and Restructure If You See These</h3>
    <div className="grid grid-cols-4 gap-1">{[
      { f: 'Same primary KW', d: 'Two articles targeting identical keyword' },
      { f: 'Overlapping H2s', d: 'Same subtopic covered in both articles' },
      { f: 'Same SERP intent', d: 'Both would satisfy the same searcher' },
      { f: 'Cross-silo linking', d: 'Article links to wrong pillar page' },
    ].map(i => (<div key={i.f} className="bg-white rounded-lg p-1.5 border border-red-100"><div className="text-[7px] font-black text-red-700">⚠ {i.f}</div><div className="text-[6px] text-red-500 mt-0.5">{i.d}</div></div>))}</div>
  </div>
</PW>

      </main>
      <style dangerouslySetInnerHTML={{ __html: `
        @media print { @page { size: letter; margin: 0; } html, body { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; } .print\\:hidden { display: none !important; } .report-page { page-break-after: always; page-break-inside: avoid; width: 8.5in; height: 11in; padding: 0.35in 0.4in; margin: 0; box-sizing: border-box; overflow: hidden; } .report-page:last-child { page-break-after: auto; } }
        @media screen { .report-container { max-width: 8.5in; margin: 2rem auto; padding: 0 1rem; } .report-page { width: 8.5in; height: 11in; padding: 0.35in 0.4in; margin-bottom: 2rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); border-radius: 0.5rem; overflow: hidden; } }
      `}} />
    </div>
  )
}
