// =============================================================================
// Golden Example — Keyword Opportunities Report (6-Page PDF Template)
// =============================================================================
// Domain: celavii.com | Date: Feb 18, 2026 | Data: keyword research pipeline
// See GOLDEN-EXAMPLE.md for the standard, page composition plan, and data contract.
// Static HTML/CSS only — no Recharts. Print-optimized 8.5×11.
// =============================================================================

'use client'

import {
  FileText, BarChart3, Target, TrendingUp, Printer, Search,
  CheckCircle, ArrowUpRight, Zap, Lightbulb, DollarSign, BookOpen,
} from 'lucide-react'

// ===== BRAND CONSTANTS =====
const BRAND = {
  name: 'Celavii', tagline: 'Creator Intelligence Platform', domain: 'celavii.com',
  date: 'February 2026', preparedFor: 'Celavii Team',
  colors: { primary: '#0066FF', secondary: '#6366F1', accent: '#10B981', orange: '#F97316', pink: '#EC4899' },
}

// ===== ⚠️  REPLACE ALL DATA BELOW WITH REAL VALUES ⚠️ =====
// These are EXAMPLE constants from celavii.com. The agent MUST replace every
// constant below with real data from the keyword research pipeline.
// The template renders with example data so you can preview layout changes,
// but ALL values must be swapped before generating the client PDF.
// After replacing, set EXAMPLE_DATA_REPLACED = true to suppress the warning.

const BASELINE = {
  domain_rating: 0, authority_score: 2, moz_da: 1,
  backlinks: 39, referring_domains: 18, organic_traffic: 0,
  ranking_keywords: 0, indexed_pages: 7, spam_score: '17%',
}
const LIGHTHOUSE = { performance: 77, seo: 100, accessibility: 89 }
const TOOLS = [
  { tool: 'run-apify-ahrefs.sh keywords', out: 'DR=0, 0 ranking keywords' },
  { tool: 'run-apify-ahrefs.sh keyword_ideas ×3', out: '44 ideas, 36 questions' },
  { tool: 'run-apify-ahrefs.sh competitors', out: '4 competitors discovered' },
  { tool: 'run-apify-serp.sh ×2', out: 'SERP features + PAA' },
  { tool: 'run-apify-autocomplete.sh ×2', out: '77 unique suggestions' },
  { tool: 'run-apify-trends.sh ×5', out: 'Trend signals + related queries' },
  { tool: 'run-apify-rank-checker.sh', out: 'Position validation' },
  { tool: 'run-seo-crawl.sh', out: '7 pages, H1/meta extracted' },
]
const SUMMARY_STATS = {
  total_keywords: 44, quick_wins: 3, low_hanging: 18, content_gaps: 12,
  rising_trends: 5, autocomplete_suggestions: 77, estimated_traffic_gain: '3,000-5,000/mo',
}

// ===== QUICK WINS (positions 11-30) =====
const QUICK_WINS = [
  { kw: 'instagram analytics tools comparison', pos: 14, vol: 100, kd: 15, action: 'Add H2 section + internal links', gain: '+40 visits/mo' },
  { kw: 'best influencer platform for small business', pos: 18, vol: 100, kd: 15, action: 'Optimize title tag + add FAQ schema', gain: '+25 visits/mo' },
  { kw: 'creator management software review', pos: 22, vol: 100, kd: 29, action: 'Write supporting article + backlink', gain: '+15 visits/mo' },
]

// ===== LOW-HANGING FRUIT (KD < 30, vol > 0) =====
const LOW_HANGING = [
  { kw: 'how to use instagram analytics', vol: 1000, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 5.0 },
  { kw: 'instagram analytics report template', vol: 100, kd: 10, label: 'Easy', cluster: 'IG Analytics', score: 0.75 },
  { kw: 'iconosquare instagram analytics', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'instagram analytics app', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'free instagram analytics', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'best instagram analytics tools 2025', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'ninjalitics instagram analytics', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'how to find instagram analytics', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'instagram analytics metrics', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'instagram engagement rate calculator', vol: 100, kd: 15, label: 'Easy', cluster: 'IG Analytics', score: 0.50 },
  { kw: 'modash influencer marketing platform', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'aspire influencer marketing platform', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'best influencer platform for small biz', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'instagram influencer marketing platform', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'influencer marketing platform for creators', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'creatoriq influencer marketing platform', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'grin influencer marketing platform', vol: 100, kd: 15, label: 'Easy', cluster: 'Platforms', score: 0.50 },
  { kw: 'creator economy tools', vol: 0, kd: 29, label: 'Medium', cluster: 'Creator Economy', score: 0.0 },
]

// ===== CONTENT GAPS (competitor keywords we don't rank for) =====
const CONTENT_GAPS = [
  { kw: 'influencer marketing platform', comp: 'Aspire', comp_pos: 3, vol: 1000, kd: 70 },
  { kw: 'influencer marketing software', comp: 'GRIN', comp_pos: 4, vol: 500, kd: 65 },
  { kw: 'creator management software', comp: 'CreatorIQ', comp_pos: 2, vol: 200, kd: 45 },
  { kw: 'influencer campaign management', comp: 'Aspire', comp_pos: 5, vol: 100, kd: 40 },
  { kw: 'influencer analytics dashboard', comp: 'Aspire', comp_pos: 7, vol: 100, kd: 15 },
  { kw: 'ugc creator platform', comp: 'GRIN', comp_pos: 8, vol: 100, kd: 15 },
  { kw: 'influencer outreach tools', comp: 'Modash', comp_pos: 6, vol: 100, kd: 15 },
  { kw: 'micro influencer platform', comp: 'Modash', comp_pos: 4, vol: 100, kd: 15 },
  { kw: 'influencer marketing roi calculator', comp: 'CreatorIQ', comp_pos: 3, vol: 100, kd: 15 },
  { kw: 'influencer marketing for startups', comp: 'Aspire', comp_pos: 9, vol: 100, kd: 10 },
  { kw: 'youtube influencer marketing', comp: 'GRIN', comp_pos: 5, vol: 100, kd: 35 },
  { kw: 'tiktok influencer marketing platform', comp: 'CreatorIQ', comp_pos: 6, vol: 100, kd: 30 },
]

// ===== RISING TRENDS (Google Trends data) =====
const TRENDS = [
  { kw: 'instagram analytics', change: '+31%', trend: 'rising', signal: 'RISING', current: 79, related: ['instagram insights 2026', 'ig analytics free', 'instagram metrics'] },
  { kw: 'influencer marketing platform', change: '+18%', trend: 'rising', signal: 'RISING', current: 65, related: ['best influencer platform', 'influencer marketing tools'] },
  { kw: 'creator economy', change: '+347%', trend: 'rising', signal: 'BREAKOUT', current: 42, related: ['creator economy tools', 'creator management'] },
  { kw: 'ugc creator', change: '+89%', trend: 'rising', signal: 'RISING', current: 55, related: ['ugc platform', 'ugc content creator'] },
  { kw: 'ai influencer marketing', change: '+215%', trend: 'rising', signal: 'BREAKOUT', current: 28, related: ['ai creator tools', 'ai influencer discovery'] },
]

// ===== AUTOCOMPLETE (Google Suggest) =====
const AUTOCOMPLETE = [
  { suggestion: 'instagram analytics for business', seed: 'instagram analytics' },
  { suggestion: 'instagram analytics not working', seed: 'instagram analytics' },
  { suggestion: 'instagram analytics dashboard free', seed: 'instagram analytics' },
  { suggestion: 'instagram analytics vs insights', seed: 'instagram analytics' },
  { suggestion: 'best influencer marketing platform free', seed: 'influencer marketing platform' },
  { suggestion: 'influencer marketing platform for small business', seed: 'influencer marketing platform' },
  { suggestion: 'influencer marketing platform pricing', seed: 'influencer marketing platform' },
  { suggestion: 'influencer marketing platform comparison 2026', seed: 'influencer marketing platform' },
]

// ===== PRIORITY RANKINGS (all keywords scored) =====
const RANKED = [
  { r: 1, kw: 'how to use instagram analytics', vol: 1000, kd: 15, trend: '↑31%', tier: 'Quick Win', score: 5.00, est: 340 },
  { r: 2, kw: 'instagram analytics', vol: 1000, kd: 70, trend: '↑31%', tier: 'Strategic', score: 1.07, est: 120 },
  { r: 3, kw: 'instagram analytics tools', vol: 1000, kd: 70, trend: '↑31%', tier: 'Strategic', score: 1.07, est: 120 },
  { r: 4, kw: 'influencer marketing platform', vol: 1000, kd: 70, trend: '↑18%', tier: 'Strategic', score: 1.07, est: 120 },
  { r: 5, kw: 'instagram analytics report template', vol: 100, kd: 10, trend: 'stable', tier: 'Quick Win', score: 0.75, est: 45 },
  { r: 6, kw: 'iconosquare instagram analytics', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 7, kw: 'instagram analytics app', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 8, kw: 'free instagram analytics', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 9, kw: 'best instagram analytics tools 2025', vol: 100, kd: 15, trend: '↑31%', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 10, kw: 'ninjalitics instagram analytics', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 11, kw: 'how to find instagram analytics', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 12, kw: 'instagram analytics for brands', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.33, est: 20 },
  { r: 13, kw: 'instagram analytics metrics', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 14, kw: 'instagram engagement rate calculator', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 15, kw: 'modash influencer marketing platform', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 16, kw: 'aspire influencer marketing platform', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 17, kw: 'best influencer platform for small biz', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 18, kw: 'instagram influencer marketing platform', vol: 100, kd: 15, trend: '↑18%', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 19, kw: 'influencer marketing platform for creators', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
  { r: 20, kw: 'creatoriq influencer marketing platform', vol: 100, kd: 15, trend: 'stable', tier: 'Quick Win', score: 0.50, est: 30 },
]

// ===== CONTENT BRIEFS (top 10 articles ready to write) =====
const BRIEFS = [
  { r: 1, title: 'How to Use Instagram Analytics: Complete 2026 Guide', slug: '/blog/instagram-analytics/how-to-use', kw: 'how to use instagram analytics', vol: 1000, wc: '2,500-3,000', intent: 'Informational' },
  { r: 2, title: 'Best Instagram Analytics Tools 2026 (Free & Paid)', slug: '/blog/instagram-analytics/best-tools-2026', kw: 'best instagram analytics tools 2025', vol: 100, wc: '2,000-2,500', intent: 'Commercial' },
  { r: 3, title: 'Instagram Analytics Report Template (Free Download)', slug: '/blog/instagram-analytics/report-template', kw: 'instagram analytics report template', vol: 100, wc: '2,000-2,500', intent: 'Informational' },
  { r: 4, title: 'Free Instagram Analytics Tools: 7 Best Options', slug: '/blog/instagram-analytics/free-tools', kw: 'free instagram analytics', vol: 100, wc: '2,000-2,500', intent: 'Commercial' },
  { r: 5, title: 'Instagram Engagement Rate Calculator + Formula', slug: '/blog/instagram-analytics/engagement-rate-calculator', kw: 'instagram engagement rate calculator', vol: 100, wc: '2,000-2,500', intent: 'Transactional' },
  { r: 6, title: 'Best Influencer Marketing Platform for Small Business', slug: '/blog/influencer-platforms/for-small-business', kw: 'best influencer platform for small biz', vol: 100, wc: '2,500-3,000', intent: 'Commercial' },
  { r: 7, title: 'Modash vs Celavii: Honest 2026 Comparison', slug: '/blog/influencer-platforms/modash-alternative', kw: 'modash influencer marketing platform', vol: 100, wc: '2,000-2,500', intent: 'Commercial' },
  { r: 8, title: 'Instagram Analytics for Brands: What to Track', slug: '/blog/instagram-analytics/for-brands', kw: 'instagram analytics for brands', vol: 100, wc: '2,000-2,500', intent: 'Informational' },
  { r: 9, title: 'Instagram Analytics Metrics That Actually Matter', slug: '/blog/instagram-analytics/metrics-that-matter', kw: 'instagram analytics metrics', vol: 100, wc: '2,500-3,000', intent: 'Informational' },
  { r: 10, title: 'Aspire vs Celavii: Features, Pricing & Verdict', slug: '/blog/influencer-platforms/aspire-alternative', kw: 'aspire influencer marketing platform', vol: 100, wc: '2,000-2,500', intent: 'Commercial' },
]

// ===== REVENUE PROJECTION =====
const REVENUE = [
  { period: '3 Months', traffic: '200-400', signups: '5-10', paid: '1-2', mrr: '$99-198' },
  { period: '6 Months', traffic: '1,300-2,100', signups: '32-52', paid: '5-8', mrr: '$495-792' },
  { period: '12 Months', traffic: '3,000-5,000', signups: '75-125', paid: '11-19', mrr: '$1,089-1,881' },
]
const REVENUE_ASSUMPTIONS = { cvr: '2.5%', trial_to_paid: '15%', aov: '$99/mo' }

// Derived
const N = 6 // total pages

// ===== REUSABLE COMPONENTS =====
const PW = ({ children, pg, noHF = false }: { children: React.ReactNode; pg: number; noHF?: boolean }) => (
  <div className="report-page bg-white relative overflow-hidden">
    <div className="absolute top-0 right-0 w-64 h-64 bg-blue-50 rounded-full blur-3xl opacity-20 -mr-32 -mt-32 print:hidden" />
    <div className="flex flex-col h-full relative z-10">
      {!noHF && <div className="mb-3 flex justify-between items-center text-[7px] font-bold text-gray-400 uppercase tracking-[0.15em] border-b border-gray-100 pb-3">
        <div className="flex items-center gap-2"><div className="w-5 h-5 bg-blue-600 rounded flex items-center justify-center"><span className="text-[10px] font-black text-white">C</span></div><span className="text-gray-500">{BRAND.name}</span><span className="text-gray-300">|</span><span>Keyword Opportunities Report</span></div>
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
const KDBadge = ({ kd, label }: { kd: number; label?: string }) => {
  const cl = kd <= 15 ? 'text-emerald-600 bg-emerald-50' : kd <= 30 ? 'text-blue-600 bg-blue-50' : kd <= 50 ? 'text-orange-600 bg-orange-50' : 'text-red-600 bg-red-50'
  const lb = label || (kd <= 15 ? 'Easy' : kd <= 30 ? 'Medium' : kd <= 50 ? 'Hard' : 'Very Hard')
  return <span className={`text-[7px] font-bold px-1.5 py-0.5 rounded ${cl}`}>{lb}</span>
}
const TierBadge = ({ tier }: { tier: string }) => {
  const cl = tier === 'Quick Win' ? 'text-emerald-600 bg-emerald-50' : tier === 'Strategic' ? 'text-blue-600 bg-blue-50' : 'text-gray-600 bg-gray-50'
  return <span className={`text-[7px] font-bold px-1.5 py-0.5 rounded ${cl}`}>{tier}</span>
}
const TrendBadge = ({ signal }: { signal: string }) => {
  const cl = signal === 'BREAKOUT' ? 'text-pink-600 bg-pink-50' : signal === 'RISING' ? 'text-emerald-600 bg-emerald-50' : 'text-gray-500 bg-gray-50'
  return <span className={`text-[7px] font-bold px-1.5 py-0.5 rounded ${cl}`}>{signal}</span>
}

// ===== MAIN COMPONENT =====
export default function KeywordOpportunitiesReport() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 to-gray-50">
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50 print:hidden shadow-sm">
        <div className="max-w-[8.5in] mx-auto px-8 py-3 flex items-center justify-between">
          <div className="flex items-center gap-6"><div className="flex items-center gap-2 text-gray-500"><FileText className="w-4 h-4" /><span className="text-sm font-semibold">Documents</span></div><div className="h-4 w-[1px] bg-gray-200" /><div className="flex items-center gap-2"><div className="w-6 h-6 rounded-lg bg-blue-600 flex items-center justify-center"><span className="text-white font-bold text-xs">C</span></div><span className="text-sm font-bold">Keyword Opportunities — {BRAND.domain}</span></div></div>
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
        <div className="text-right text-[10px] text-gray-400 font-medium"><div>{BRAND.date}</div><div>Prepared for {BRAND.preparedFor}</div></div>
      </div>
      <div className="pt-8">
        <div className="text-[10px] font-bold text-blue-600 uppercase tracking-[0.25em] mb-2">SEO Keyword Research</div>
        <h1 className="text-[38px] font-black tracking-[-0.03em] text-gray-900 leading-[1.1]">Keyword<br /><span className="bg-gradient-to-r from-blue-600 to-cyan-500 bg-clip-text text-transparent">Opportunities</span></h1>
        <div className="mt-3 text-[12px] text-gray-500 font-medium max-w-[70%]">
          A data-driven analysis of {SUMMARY_STATS.total_keywords} keyword opportunities across {LOW_HANGING.length} low-hanging fruit, {CONTENT_GAPS.length} content gaps, and {TRENDS.length} rising trends — with prioritized action plan and revenue projection.
        </div>
      </div>
    </div>
    {/* Hero stats */}
    <div className="mt-auto grid grid-cols-4 gap-3 mb-8">
      {[
        { label: 'Keywords Analyzed', val: SUMMARY_STATS.total_keywords.toString(), color: BRAND.colors.primary },
        { label: 'Quick Wins (p.11-30)', val: QUICK_WINS.length.toString(), color: BRAND.colors.accent },
        { label: 'Content Gaps', val: CONTENT_GAPS.length.toString(), color: BRAND.colors.orange },
        { label: 'Est. Traffic Gain', val: SUMMARY_STATS.estimated_traffic_gain, color: BRAND.colors.secondary },
      ].map(s => (
        <div key={s.label} className="bg-gray-50 rounded-xl p-4 border border-gray-100">
          <div className="text-[28px] font-black tracking-tight" style={{ color: s.color }}>{s.val}</div>
          <div className="text-[9px] font-bold text-gray-400 uppercase tracking-[0.1em] mt-1">{s.label}</div>
        </div>
      ))}
    </div>
    {/* Domain baseline */}
    <div className="bg-gray-900 rounded-2xl p-5 mb-4">
      <div className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-3">Current Domain Baseline — {BRAND.domain}</div>
      <div className="grid grid-cols-4 gap-4">
        {[
          { label: 'Domain Rating', val: BASELINE.domain_rating.toString(), sub: 'Ahrefs' },
          { label: 'Backlinks', val: BASELINE.backlinks.toString(), sub: `${BASELINE.referring_domains} referring domains` },
          { label: 'Organic Traffic', val: BASELINE.organic_traffic.toString(), sub: 'Monthly visits' },
          { label: 'Indexed Pages', val: BASELINE.indexed_pages.toString(), sub: `Lighthouse: ${LIGHTHOUSE.performance}/100` },
        ].map(m => (
          <div key={m.label}>
            <div className="text-[22px] font-black text-white">{m.val}</div>
            <div className="text-[8px] font-bold text-gray-400">{m.label}</div>
            <div className="text-[7px] text-gray-500">{m.sub}</div>
          </div>
        ))}
      </div>
    </div>
    {/* Tools */}
    <div className="bg-blue-50 rounded-xl p-3 border border-blue-100">
      <div className="text-[7px] font-black text-blue-600 uppercase tracking-widest mb-1.5">Data Sources ({TOOLS.length} Tools)</div>
      <div className="grid grid-cols-4 gap-1.5">{TOOLS.map(t => (
        <div key={t.tool} className="text-[6.5px]"><span className="font-bold text-gray-700">{t.tool}</span><span className="text-gray-400"> → {t.out}</span></div>
      ))}</div>
    </div>
    <footer className="mt-4 flex justify-between items-center text-[7px] font-bold text-gray-300 uppercase tracking-[0.15em]"><div>&copy; 2026 {BRAND.name} — Confidential</div><div>Page 1 of {N}</div></footer>
  </div>
</PW>

{/* PAGE 2: QUICK WINS + LOW-HANGING FRUIT */}
<PW pg={2}>
  <SH title="Quick Wins" sub={`${QUICK_WINS.length} keywords at positions 11-30 — optimize to push to page 1`} icon={Zap} color={BRAND.colors.accent} />
  <div className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-4">
    <table className="w-full text-[8px]"><thead><tr className="border-b border-gray-200">
      <th className="text-left py-1 font-black text-gray-400 text-[7px]">Keyword</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-8">Pos</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-8">Vol</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-8">KD</th>
      <th className="text-left py-1 font-black text-gray-400 text-[7px]">Action</th>
      <th className="text-right py-1 font-black text-emerald-500 text-[7px] w-16">Est. Gain</th>
    </tr></thead><tbody>{QUICK_WINS.map((k, i) => (
      <tr key={k.kw} className={`border-b border-gray-50 ${i === 0 ? 'bg-emerald-50/50' : ''}`}>
        <td className="py-1.5 font-bold text-gray-800">{k.kw}</td>
        <td className="py-1.5 text-center"><span className="text-[7px] font-bold px-1.5 py-0.5 rounded bg-orange-50 text-orange-600">#{k.pos}</span></td>
        <td className="py-1.5 text-center text-gray-600">{k.vol}</td>
        <td className="py-1.5 text-center"><KDBadge kd={k.kd} /></td>
        <td className="py-1.5 text-gray-600">{k.action}</td>
        <td className="py-1.5 text-right font-bold text-emerald-600">{k.gain}</td>
      </tr>
    ))}</tbody></table>
  </div>

  <SH title="Low-Hanging Fruit" sub={`${LOW_HANGING.length} keywords with KD ≤ 30 — easiest to rank for`} icon={Target} color={BRAND.colors.primary} />
  <div className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none">
    <table className="w-full text-[8px]"><thead><tr className="border-b border-gray-200">
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-4">#</th>
      <th className="text-left py-1 font-black text-gray-400 text-[7px]">Keyword</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-8">Vol</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-8">KD</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-12">Difficulty</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-16">Cluster</th>
      <th className="text-center py-1 font-black text-gray-400 text-[7px] w-8">Score</th>
    </tr></thead><tbody>{LOW_HANGING.map((k, i) => (
      <tr key={k.kw} className={`border-b border-gray-50 ${i === 0 ? 'bg-emerald-50/30' : i % 2 === 0 ? 'bg-gray-50/30' : ''}`}>
        <td className="py-1 text-center font-black text-gray-400">{i + 1}</td>
        <td className="py-1 font-bold text-gray-800">{k.kw}</td>
        <td className="py-1 text-center text-gray-600">{k.vol.toLocaleString()}</td>
        <td className="py-1 text-center text-gray-600">{k.kd}</td>
        <td className="py-1 text-center"><KDBadge kd={k.kd} label={k.label} /></td>
        <td className="py-1 text-center"><span className={`text-[6.5px] font-bold px-1.5 py-0.5 rounded ${k.cluster === 'IG Analytics' ? 'bg-blue-50 text-blue-600' : k.cluster === 'Platforms' ? 'bg-indigo-50 text-indigo-600' : 'bg-purple-50 text-purple-600'}`}>{k.cluster}</span></td>
        <td className="py-1 text-center font-black text-blue-600">{k.score.toFixed(2)}</td>
      </tr>
    ))}</tbody></table>
  </div>
  <div className="mt-2 p-2 bg-blue-50 rounded-lg border border-blue-100 text-[7.5px] text-blue-700">
    <span className="font-bold">Scoring Formula:</span> Priority = (Volume × CTR × Trend↑) / (KD × Effort) — higher = easier win with more impact
  </div>
</PW>

{/* PAGE 3: CONTENT GAPS + TRENDS */}
<PW pg={3}>
  <SH title="Content Gaps" sub={`${CONTENT_GAPS.length} keywords competitors rank for — you don't`} icon={Search} color={BRAND.colors.orange} />
  <div className="bg-gray-900 rounded-2xl p-3 mb-4">
    <table className="w-full text-[8px]"><thead><tr className="border-b border-white/10">
      <th className="text-left py-1 font-black text-gray-500 text-[7px]">Keyword</th>
      <th className="text-left py-1 font-black text-gray-500 text-[7px] w-16">Competitor</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-12">Their Pos</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-8">Vol</th>
      <th className="text-center py-1 font-black text-gray-500 text-[7px] w-8">KD</th>
      <th className="text-center py-1 font-black text-emerald-500 text-[7px] w-12">Your Pos</th>
    </tr></thead><tbody>{CONTENT_GAPS.map(g => (
      <tr key={g.kw} className="border-b border-white/5">
        <td className="py-1.5 font-bold text-white">{g.kw}</td>
        <td className="py-1.5 text-cyan-400 font-bold">{g.comp}</td>
        <td className="py-1.5 text-center text-gray-400">#{g.comp_pos}</td>
        <td className="py-1.5 text-center text-gray-400">{g.vol}</td>
        <td className="py-1.5 text-center"><span className={`text-[7px] font-bold px-1.5 py-0.5 rounded ${g.kd <= 15 ? 'bg-emerald-900/30 text-emerald-400' : g.kd <= 30 ? 'bg-blue-900/30 text-blue-400' : g.kd <= 50 ? 'bg-orange-900/30 text-orange-400' : 'bg-red-900/30 text-red-400'}`}>{g.kd}</span></td>
        <td className="py-1.5 text-center text-red-400 font-bold">Not ranking</td>
      </tr>
    ))}</tbody></table>
  </div>

  <SH title="Rising Trends" sub={`${TRENDS.length} keywords with significant Google Trends momentum`} icon={TrendingUp} color={BRAND.colors.accent} />
  <div className="grid grid-cols-1 gap-2">
    {TRENDS.map(t => (
      <div key={t.kw} className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none">
        <div className="flex items-center justify-between mb-2">
          <div className="flex items-center gap-2">
            <span className="text-[10px] font-bold text-gray-900">{t.kw}</span>
            <TrendBadge signal={t.signal} />
          </div>
          <div className="flex items-center gap-2">
            <span className="text-[9px] font-black text-emerald-600">{t.change}</span>
            <span className="text-[7px] text-gray-400">current: {t.current}/100</span>
          </div>
        </div>
        {/* Trend bar */}
        <div className="h-2 bg-gray-100 rounded-full overflow-hidden mb-1.5">
          <div className="h-full rounded-full bg-gradient-to-r from-emerald-400 to-emerald-500" style={{ width: `${t.current}%` }} />
        </div>
        <div className="flex gap-1.5">{t.related.map(r => (
          <span key={r} className="text-[6.5px] px-1.5 py-0.5 rounded bg-gray-50 text-gray-500 border border-gray-100">{r}</span>
        ))}</div>
      </div>
    ))}
  </div>

  <div className="mt-3 bg-emerald-50 rounded-xl p-2.5 border border-emerald-100">
    <div className="text-[8px] font-bold text-emerald-700">Early Mover Advantage</div>
    <div className="text-[7px] text-emerald-600 mt-0.5">Keywords marked BREAKOUT (+100%+) indicate explosive growth. Publishing content now captures traffic before competitors react. &ldquo;AI influencer marketing&rdquo; at +215% is the highest-value emerging opportunity.</div>
  </div>
</PW>

{/* PAGE 4: LONG-TAIL EXPANSION + AUTOCOMPLETE */}
<PW pg={4}>
  <SH title="Long-Tail Expansion" sub={`${SUMMARY_STATS.autocomplete_suggestions} real Google Autocomplete suggestions`} icon={Lightbulb} color={BRAND.colors.secondary} />
  <div className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-4">
    <div className="text-[7px] font-black text-gray-400 uppercase tracking-widest mb-2">Sample Autocomplete Suggestions (8 of {SUMMARY_STATS.autocomplete_suggestions})</div>
    <div className="grid grid-cols-2 gap-1.5">
      {AUTOCOMPLETE.map(a => (
        <div key={a.suggestion} className="flex items-center gap-2 text-[8px] py-1 px-2 bg-gray-50 rounded-lg">
          <Search className="w-3 h-3 text-gray-300 flex-shrink-0" />
          <span className="text-gray-700 font-medium">{a.suggestion}</span>
          <span className="ml-auto text-[6px] text-gray-400 flex-shrink-0">from: {a.seed}</span>
        </div>
      ))}
    </div>
    <div className="mt-2 text-[7px] text-gray-400">+ {SUMMARY_STATS.autocomplete_suggestions - AUTOCOMPLETE.length} more suggestions available in the full research file</div>
  </div>

  <SH title="All Keywords — Priority Rankings" sub={`Top 20 of ${SUMMARY_STATS.total_keywords} keywords ranked by priority score`} icon={BarChart3} />
  <div className="bg-white rounded-xl border border-gray-200 p-2 shadow-sm print:shadow-none">
    <table className="w-full text-[7.5px]"><thead><tr className="border-b border-gray-200">
      <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-4">#</th>
      <th className="text-left py-0.5 font-black text-gray-400 text-[6.5px]">Keyword</th>
      <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-8">Vol</th>
      <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-6">KD</th>
      <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-10">Trend</th>
      <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-14">Tier</th>
      <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-8">Score</th>
      <th className="text-right py-0.5 font-black text-gray-400 text-[6.5px] w-10">Est.</th>
    </tr></thead><tbody>{RANKED.map(k => (
      <tr key={k.r} className={`border-b border-gray-50 ${k.r === 1 ? 'bg-emerald-50' : k.r % 2 === 0 ? 'bg-gray-50/30' : ''}`}>
        <td className="py-[2px] text-center font-black text-gray-400">{k.r}</td>
        <td className="py-[2px] font-bold text-gray-800">{k.kw}</td>
        <td className="py-[2px] text-center text-gray-600">{k.vol.toLocaleString()}</td>
        <td className="py-[2px] text-center text-gray-600">{k.kd}</td>
        <td className="py-[2px] text-center"><span className={`text-[6px] font-bold ${k.trend.startsWith('↑') ? 'text-emerald-600' : 'text-gray-400'}`}>{k.trend}</span></td>
        <td className="py-[2px] text-center"><TierBadge tier={k.tier} /></td>
        <td className="py-[2px] text-center font-black text-blue-600">{k.score.toFixed(2)}</td>
        <td className="py-[2px] text-right text-gray-500">{k.est}/mo</td>
      </tr>
    ))}</tbody></table>
    <div className="mt-1 pt-1 border-t border-gray-100 text-[7px] text-gray-400">+ {SUMMARY_STATS.total_keywords - RANKED.length} additional keywords in the full research file</div>
  </div>
</PW>

{/* PAGE 5: CONTENT BRIEFS */}
<PW pg={5}>
  <SH title="Content Briefs" sub="Top 10 articles ready to write — prioritized by opportunity score" icon={BookOpen} color={BRAND.colors.primary} />
  <div className="space-y-2">
    {BRIEFS.map(b => (
      <div key={b.r} className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none">
        <div className="flex items-start justify-between mb-1.5">
          <div className="flex items-center gap-2">
            <span className="text-[9px] font-black text-blue-600 bg-blue-50 rounded-lg w-6 h-6 flex items-center justify-center">#{b.r}</span>
            <div>
              <div className="text-[9px] font-bold text-gray-900">{b.title}</div>
              <div className="text-[7px] text-gray-400 font-mono mt-0.5">{b.slug}</div>
            </div>
          </div>
          <span className={`text-[6.5px] font-bold px-1.5 py-0.5 rounded ${b.intent === 'Informational' ? 'bg-blue-50 text-blue-600' : b.intent === 'Commercial' ? 'bg-purple-50 text-purple-600' : 'bg-emerald-50 text-emerald-600'}`}>{b.intent}</span>
        </div>
        <div className="flex gap-4 text-[7px]">
          <div><span className="text-gray-400">Keyword:</span> <span className="font-bold text-gray-700">{b.kw}</span></div>
          <div><span className="text-gray-400">Vol:</span> <span className="font-bold text-gray-700">{b.vol}</span></div>
          <div><span className="text-gray-400">Word Count:</span> <span className="font-bold text-gray-700">{b.wc}</span></div>
        </div>
      </div>
    ))}
  </div>
  <div className="mt-2 p-2 bg-blue-50 rounded-lg border border-blue-100 text-[7.5px] text-blue-700">
    <span className="font-bold">SOP Compliance:</span> All briefs have unique H1s, unique target keywords, and follow the Product SEO + LLM SOP (2026) cannibalization rules.
  </div>
</PW>

{/* PAGE 6: REVENUE PROJECTION + NEXT STEPS */}
<PW pg={6}>
  <SH title="Revenue Projection" sub="Estimated impact from executing the keyword opportunity plan" icon={DollarSign} color={BRAND.colors.accent} />
  <div className="bg-gray-900 rounded-2xl p-4 mb-4">
    <table className="w-full text-[9px]"><thead><tr className="border-b border-white/10">
      <th className="text-left py-1.5 font-black text-gray-400 text-[8px]">Period</th>
      <th className="text-center py-1.5 font-black text-gray-400 text-[8px]">Organic Traffic</th>
      <th className="text-center py-1.5 font-black text-gray-400 text-[8px]">Signups ({REVENUE_ASSUMPTIONS.cvr})</th>
      <th className="text-center py-1.5 font-black text-gray-400 text-[8px]">Paid ({REVENUE_ASSUMPTIONS.trial_to_paid})</th>
      <th className="text-right py-1.5 font-black text-emerald-400 text-[8px]">MRR ({REVENUE_ASSUMPTIONS.aov})</th>
    </tr></thead><tbody>{REVENUE.map((r, i) => (
      <tr key={r.period} className={`border-b border-white/5 ${i === REVENUE.length - 1 ? 'bg-emerald-900/20' : ''}`}>
        <td className="py-2 font-bold text-white text-[10px]">{r.period}</td>
        <td className="py-2 text-center text-gray-300">{r.traffic}</td>
        <td className="py-2 text-center text-gray-300">{r.signups}</td>
        <td className="py-2 text-center text-gray-300">{r.paid}</td>
        <td className="py-2 text-right font-black text-emerald-400 text-[11px]">{r.mrr}</td>
      </tr>
    ))}</tbody></table>
    <div className="mt-3 pt-2 border-t border-white/10 text-[7px] text-gray-500">
      Assumptions: {REVENUE_ASSUMPTIONS.cvr} visitor→trial CVR, {REVENUE_ASSUMPTIONS.trial_to_paid} trial→paid, {REVENUE_ASSUMPTIONS.aov} per user. Based on top 20 keyword traffic estimates.
    </div>
  </div>

  <SH title="Recommended Next Steps" sub="Prioritized action plan to capture these opportunities" icon={ArrowUpRight} color={BRAND.colors.primary} />
  <div className="grid grid-cols-3 gap-3 mb-4">
    {[
      { phase: 'Week 1-2', title: 'Foundation', color: BRAND.colors.primary, items: [
        'Set up /blog directory + CMS', 'Publish #1 priority article', 'Fix quick win title tags',
        'Add FAQ schema to top pages', 'Submit sitemap to GSC',
      ]},
      { phase: 'Week 3-6', title: 'Content Push', color: BRAND.colors.accent, items: [
        'Publish 6 articles (3/theme)', 'Competitor comparison pages', 'Build 5 backlinks/week',
        'Interlink new content to product', 'Monitor indexing in GSC',
      ]},
      { phase: 'Week 7-12', title: 'Scale & Optimize', color: BRAND.colors.secondary, items: [
        'Publish remaining briefs', 'Re-run rank checker', 'Optimize based on GSC data',
        'Expand to rising trend keywords', 'Plan Phase 2 content silos',
      ]},
    ].map(p => (
      <div key={p.phase} className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none">
        <div className="text-[7px] font-black uppercase tracking-widest mb-0.5" style={{ color: p.color }}>{p.phase}</div>
        <div className="text-[10px] font-bold text-gray-900 mb-2">{p.title}</div>
        <div className="space-y-1">{p.items.map(item => (
          <div key={item} className="flex items-start gap-1.5 text-[7.5px] text-gray-600">
            <CheckCircle className="w-3 h-3 text-gray-300 flex-shrink-0 mt-0.5" />
            {item}
          </div>
        ))}</div>
      </div>
    ))}
  </div>

  {/* Call to action */}
  <div className="bg-gradient-to-r from-blue-600 to-cyan-500 rounded-2xl p-5 text-center">
    <div className="text-[13px] font-black text-white mb-1">Ready to Execute?</div>
    <div className="text-[9px] text-blue-100 mb-3 max-w-[60%] mx-auto">
      Run <span className="font-mono bg-white/20 px-1.5 py-0.5 rounded">/content_cluster {BRAND.domain} &quot;instagram analytics&quot;</span> to generate the full content silo plan with article briefs, interlinking map, and publication schedule.
    </div>
    <div className="text-[8px] text-blue-200">Or run <span className="font-mono bg-white/10 px-1 py-0.5 rounded">/seo_strategy {BRAND.domain}</span> for the complete 6-phase strategy engagement.</div>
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
